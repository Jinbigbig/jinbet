#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历史赔率补录：从体彩官方接口回填缺失场次的赔率，一次补四个库。

数据源（官方，均带最终赔率）：
  1. getUniformMatchResultV1.qry —— 近 N 天赛果列表（matchId / 编号 / 日期 / h,d,a / goalLine）
  2. getFixedBonusV1.qry?clientCode=3001&matchId=<mid> —— 单场全玩法赔率及每次变化的时点序列
     （hadList / hhadList / crsList / ttgList / hafuList，各带 updateDate+updateTime）

补录目标：
  1. jinbet/odds_data.json        —— matlas import 的赔率主源（页面赔率显示）
  2. jinbet/index.html ODDS 常量  —— update_odds_net 每次重建 odds_data.json 的上游，必须同写否则会被覆盖
  3. matlas/data/odds_full.json   —— 宿主每分钟采集快照（live_server / db_sync / 上下文用）
  4. matlas/data/odds_ticks.json  —— 盘口时序曲线（按官方时点恢复，只补 KEEP_DAYS 内日期）

合并规则：已有编号且胜平负非空的场次跳过（不覆盖当日实时抓到的在售价）；
空缺场次新增；已有但赔率为空的字段级补全。

用法：
    python _backfill_odds_history.py             # 补录最近 10 天
    python _backfill_odds_history.py --days 15   # 自定义回看天数
    python _backfill_odds_history.py --dry-run   # 只统计缺口不写盘
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
from update_odds_net import (  # noqa: E402
    _CRS_KEY_MAP as CRS_KEY_MAP, _TTG_KEY_MAP as TTG_KEY_MAP,
    _HAFU_KEY_MAP as HAFU_KEY_MAP, canonical_team_name,
    fetch_results, parse_js_obj_to_json,
)

MATLAS_DATA = Path("C:/Users/Jin/matlas/data")
ODDS_JSON = BASE / "odds_data.json"
INDEX_HTML = BASE / "index.html"
ODDS_FULL = MATLAS_DATA / "odds_full.json"
ODDS_TICKS = MATLAS_DATA / "odds_ticks.json"
TICKS_KEEP_DAYS = 7          # 与 _fetch_odds_ticks.py 的 KEEP_DAYS 对齐

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
    "Referer": "https://www.sporttery.cn/jc/zqdz/",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
}


def _api(url: str, timeout: int = 20):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _last(rows: list) -> dict:
    """取列表中最后一个快照（按 updateDate+updateTime）。"""
    return sorted(rows, key=lambda r: (str(r.get("updateDate") or ""),
                                       str(r.get("updateTime") or "")))[-1] if rows else {}


def _clean(src: dict, table: dict) -> dict:
    """官方 key 映射为中文玩法项；剔除 'f' 结尾的开关位与 0 值。"""
    out = {}
    for k, label in table.items():
        v = str(src.get(k) or "").strip()
        if v and float(v) > 0:
            out[label] = v
    return out


def fetch_detail(match_id) -> dict | None:
    """单场全玩法赔率 + 时点序列。"""
    try:
        d = _api("https://webapi.sporttery.cn/gateway/uniform/football/"
                 f"getFixedBonusV1.qry?clientCode=3001&matchId={match_id}")
    except Exception as e:  # noqa: BLE001
        print(f"  [跳过] matchId={match_id} 详情获取失败 {type(e).__name__}: {e}")
        return None
    if not d.get("success"):
        return None
    return d.get("value") or None


def build_entry(m: dict, detail: dict, league: str) -> dict:
    """赛果行 + 单场详情 → odds_data.json 条目（键 date_主_客 的值）。"""
    home = canonical_team_name(m.get("allHomeTeam") or m.get("homeTeam") or "")
    away = canonical_team_name(m.get("allAwayTeam") or m.get("awayTeam") or "")
    oh = detail.get("oddsHistory") or {}

    had, hhad = _last(oh.get("hadList") or []), _last(oh.get("hhadList") or [])
    if not had:
        had = {"h": m.get("h"), "d": m.get("d"), "a": m.get("a")}
    rq_handicap = str(hhad.get("goalLine") or m.get("goalLine") or "")

    crs = _clean(_last(oh.get("crsList") or {}) or {}, CRS_KEY_MAP)
    ttg = _clean(_last(oh.get("ttgList") or {}) or {}, TTG_KEY_MAP)
    hafu = _clean(_last(oh.get("hafuList") or {}) or {}, HAFU_KEY_MAP)

    rq = []
    if rq_handicap and any(str(hhad.get(k) or "").strip() for k in ("h", "d", "a")):
        rq.append({"handicap": rq_handicap,
                   "胜": str(hhad.get("h") or ""), "平": str(hhad.get("d") or ""),
                   "负": str(hhad.get("a") or "")})
    return {
        "胜": str(had.get("h") or ""), "平": str(had.get("d") or ""), "负": str(had.get("a") or ""),
        "让球": rq, "比分": crs, "总进球": ttg, "半全场": hafu,
        "league": league, "matchId": str(m.get("matchId") or ""),
        "matchNumStr": str(m.get("matchNumStr") or ""), "matchNo": str(m.get("matchNum") or ""),
        "home": home, "away": away,
    }


def build_tick_points(detail: dict) -> list[dict]:
    """hadList/hhadList 官方时点 → 盘口时序点（按分钟合并，含让球）。"""
    oh = detail.get("oddsHistory") or {}
    buckets: dict[str, dict] = {}
    for row in oh.get("hadList") or []:
        t = f"{row.get('updateDate','')} {str(row.get('updateTime',''))[:5]}".strip()
        b = buckets.setdefault(t, {})
        b["胜"], b["平"], b["负"] = row.get("h"), row.get("d"), row.get("a")
    for row in oh.get("hhadList") or []:
        if not str(row.get("goalLine") or "").strip():
            continue
        t = f"{row.get('updateDate','')} {str(row.get('updateTime',''))[:5]}".strip()
        b = buckets.setdefault(t, {})
        b["让球"] = [{"handicap": str(row.get("goalLine")),
                     "胜": row.get("h"), "平": row.get("d"), "负": row.get("a")}]
    out = []
    for t in sorted(buckets):
        b = buckets[t]
        if not any(b.get(k) for k in ("胜", "平", "负")):
            continue
        try:
            pt = {"t": t,
                  "胜": round(float(b.get("胜")), 3), "平": round(float(b.get("平")), 3),
                  "负": round(float(b.get("负")), 3), "让球": b.get("让球") or []}
        except (TypeError, ValueError):
            continue
        out.append(pt)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="体彩历史赔率补录")
    ap.add_argument("--days", type=int, default=10, help="回看天数（默认 10）")
    ap.add_argument("--date", help="只补指定日期 YYYY-MM-DD（其它日期的缺口不动）")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    # ---- 1. 赛果列表（近 N 天，含未开赛的在售场次） ----
    raw = fetch_results(days_back=args.days)
    if not raw:
        print("[补录] 赛果接口不可用，中止")
        return 1
    matches = json.loads(raw).get("value", {}).get("matchResult") or []
    matches = [m for m in matches
               if m.get("matchDate") and str(m.get("matchNumStr") or "").strip()]
    if args.date:
        matches = [m for m in matches if m.get("matchDate") == args.date]
    print(f"[补录] 赛果接口近 {args.days} 天 {len(matches)} 场" + (f"（限定 {args.date}）" if args.date else ""))

    # ---- 2. 现有库 ----
    html = INDEX_HTML.read_text(encoding="utf-8")
    m = re.search(r"const ODDS = \{([\s\S]*?)\};", html)
    merged: dict[str, dict] = {}          # 键 date_主_客
    if m:
        merged = json.loads(parse_js_obj_to_json("{" + m.group(1) + "}"))
    try:
        od = json.loads(ODDS_JSON.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        od = {"updated": "", "count": 0, "data": {}}
    league_by_key = {}
    for item in (od.get("data") or {}).values():
        dk = str(item.get("date_key") or "")
        if dk:
            league_by_key[dk] = str(item.get("league") or "")

    def okey(date: str, num: str, home: str, away: str) -> str:
        return f"{date}_{home}_{away}"

    have: dict[tuple, str] = {}
    for key, item in merged.items():
        parts = key.split("_", 2)
        num = str(item.get("matchNumStr") or "")
        if len(parts) == 3:
            if num:
                have[(parts[0], num)] = key
            have.setdefault((parts[0], parts[1], parts[2]), key)

    def entry_has_odds(item: dict) -> bool:
        # 让球玩法单独开的场次（强弱悬殊盘）胜平负官方本来就为空，让球有价即算已补
        return bool(str(item.get("胜") or "").strip()) or bool(item.get("让球"))

    # ---- 3. 逐场补缺 ----
    todo = []
    for mrow in matches:
        date = mrow["matchDate"]
        num = str(mrow["matchNumStr"])
        key = have.get((date, num))
        if key and entry_has_odds(merged[key]):
            continue                       # 已有赔率，不动
        todo.append(mrow)
    print(f"[补录] 缺口 {len(todo)} 场（已跳过有赔率的场次）")

    if args.dry_run:
        from collections import Counter
        c = Counter(x["matchDate"] for x in todo)
        print("[补录] dry-run 按日缺口:", dict(sorted(c.items())))
        return 0

    added = filled = 0
    for mrow in todo:
        detail = fetch_detail(mrow["matchId"])
        if not detail:
            continue
        date = mrow["matchDate"]
        num = str(mrow["matchNumStr"])
        league = league_by_key.get(f"{date}_{canonical_team_name(mrow.get('allHomeTeam') or '')}_{canonical_team_name(mrow.get('allAwayTeam') or '')}", "") \
            or str(detail.get("oddsHistory", {}).get("leagueAbbName") or "")
        e = build_entry(mrow, detail, league)
        home, away = e["home"], e["away"]
        key = okey(date, num, home, away)
        old = merged.get(key)
        if old is None:
            merged[key] = e
            have[(date, num)] = key
            added += 1
        else:                              # 已有条目但赔率为空 → 字段级补全
            for k, v in e.items():
                if v and not old.get(k):
                    old[k] = v
            filled += 1
        time.sleep(0.2)

    print(f"[补录] odds_data/index：新增 {added} 场，补全 {filled} 场")

    # ---- 4. 回写 odds_data.json ----
    # vs_key = '主 vs 客' 不含日期：同对阵跨年/跨期会撞键，保留营业日较新的条目
    def _dk_newer(a: dict, b: dict) -> bool:
        return str(a.get("date_key", "")) > str(b.get("date_key", ""))

    data_out: dict[str, dict] = {}
    for key, item in merged.items():
        date, home, away = (key.split("_", 2) + ["", ""])[:3]
        vs_key = f"{home} vs {away}"
        entry = {
            "胜": str(item.get("胜") or ""), "平": str(item.get("平") or ""),
            "负": str(item.get("负") or ""), "让球": item.get("让球") or [],
            "比分": item.get("比分") or {}, "总进球": item.get("总进球") or {},
            "半全场": item.get("半全场") or {},
            "league": item.get("league") or league_by_key.get(key, ""),
            "date_key": key,
        }
        if item.get("matchId"):
            entry["matchId"] = str(item["matchId"])
        if item.get("matchNumStr"):
            entry["matchNumStr"] = str(item["matchNumStr"])
        if item.get("matchNo"):
            entry["matchNo"] = str(item["matchNo"])
        old = data_out.get(vs_key)
        if old is None or _dk_newer(entry, old):
            data_out[vs_key] = entry
    od["updated"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    od["count"] = len(data_out)
    od["data"] = data_out
    ODDS_JSON.write_text(json.dumps(od, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---- 5. 回写 index.html ODDS 常量（与 --results-only 同款 pretty 格式，保留 home/away/league） ----
    odds_pattern = r"const ODDS = \{([\s\S]*?)\};"
    odds_js = json.dumps(merged, ensure_ascii=False, indent=2)
    html = re.sub(odds_pattern, f"const ODDS = {odds_js};", html, count=1)
    INDEX_HTML.write_text(html, encoding="utf-8")

    # ---- 6. 回写 matlas odds_full.json ----
    try:
        of = json.loads(ODDS_FULL.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        of = {"updated": "", "source": "", "count": 0, "data": {}}
    of_added = 0
    for key, item in merged.items():
        num = str(item.get("matchNumStr") or "")
        date = key.split("_", 2)[0] if "_" in key else ""
        if not date or not num:
            continue
        code = f"{date}_{num}"
        if code in of["data"]:
            continue
        of["data"][code] = {
            "spf": {"胜": str(item.get("胜") or ""), "平": str(item.get("平") or ""),
                    "负": str(item.get("负") or "")},
            "rq": item.get("让球") or [],
            "score": item.get("比分") or {}, "goals": item.get("总进球") or {},
            "htft": item.get("半全场") or {},
        }
        of_added += 1
    of["updated"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    of["count"] = len(of["data"])
    ODDS_FULL.write_text(json.dumps(of, ensure_ascii=False, separators=(",", ":")),
                         encoding="utf-8")
    print(f"[补录] odds_full：新增 {of_added} 场 → 共 {of['count']}")

    # ---- 7. 回写 matlas odds_ticks.json（近 N 天，按官方时点恢复曲线） ----
    # 不只补 odds_data 缺口场：窗口内全部场次都逐场对官方时点序列做合并去重
    # （11-21 起宿主每分钟链断了十来天，大量场次只有初盘一个点）。
    cutoff = (dt.datetime.now() - dt.timedelta(days=TICKS_KEEP_DAYS)).strftime("%Y-%m-%d")
    try:
        tk = json.loads(ODDS_TICKS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        tk = {"updated": "", "ticks": {}}
    tk.setdefault("ticks", {})
    tk_added = tk_matches = 0
    for mrow in matches:
        date = mrow["matchDate"]
        if date < cutoff:
            continue
        detail = fetch_detail(mrow["matchId"])
        if not detail:
            continue
        pts = build_tick_points(detail)
        if not pts:
            continue
        home = canonical_team_name(mrow.get("allHomeTeam") or "")
        away = canonical_team_name(mrow.get("allAwayTeam") or "")
        tkey = f"{date}_{home}_{away}"
        seq = tk["ticks"].setdefault(tkey, [])
        have_t = {str(p.get("t", "")) for p in seq}
        new_pts = [p for p in pts if p["t"] not in have_t]
        if not new_pts:
            continue
        seq.extend(new_pts)
        seq.sort(key=lambda p: str(p.get("t", "")))
        tk["ticks"][tkey] = seq
        tk_added += len(new_pts)
        tk_matches += 1
        time.sleep(0.2)
    tk["updated"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    ODDS_TICKS.write_text(json.dumps(tk, ensure_ascii=False, separators=(",", ":")),
                          encoding="utf-8")
    print(f"[补录] odds_ticks：{tk_matches} 场恢复 {tk_added} 个时点")

    print("[补录] 完成 → odds_data.json / index.html / odds_full.json / odds_ticks.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
