# -*- coding: utf-8 -*-
# 由 _calc_result.json + _data_batch*.json 生成 2026-09-05 V2.2 报告
# 版式严格复刻 2026-07-21 风格（与上午云端旧版一致）：CSS 直接取自 _old_0905.html
import json, re, html, datetime, math, os
from collections import Counter

# 选取算法（比分精选 / 大胆档）统一由 selection_algo 提供，本文件只做渲染。
# 每日优化脚本 _optimize_selection.py 引用同一模块，避免两份实现口径漂移。
import selection_algo as SA

CALC = json.load(open('_calc_result.json', encoding='utf-8'))
MATCHES = CALC['matches']
CALIB = CALC['calibration']
TODAY = CALC['today']


# ---------- 赛前信息（可选数据，缺失不影响出报告）----------
# 伤停：_fetch_injuries.py 产出 injuries.json（德甲官方 Team News / 荷甲 FCUpdate）
# 天气：_fetch_weather.py 产出 weather.json（Open-Meteo，比赛当地 18:00-23:00）
def _load_json_soft(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except Exception:
        return default


# 赛前情报（直播吧赛前新闻，_fetch_intel.py 产出，按场次编号索引）
INTEL = (_load_json_soft('intel.json', {}) or {}).get('matches') or {}
INTEL_AT = ((_load_json_soft('intel.json', {}) or {}).get('updated') or '')[:16]

INJ = (_load_json_soft('injuries.json', {}) or {}).get('teams') or {}
_LIN = _load_json_soft('lineups.json', {}) or {}
LIN = _LIN.get('matches') or {}
LIN_AT = (_LIN.get('updated') or '')[:16]
_LIN_DATE = _LIN.get('date') or ''
_HKJ = _load_json_soft('hkjc.json', {}) or {}
HJ = _HKJ.get('matches') or {}
HKJ_AT = (_HKJ.get('updated') or '')[:16]
_HKJ_DATE = _HKJ.get('date') or ''
_WEA = _load_json_soft('weather.json', {}) or {}
WEA = _WEA.get('matches') or {}
WEA_AT = (_WEA.get('updated') or '')[:16]
INJ_AT = ((_load_json_soft('injuries.json', {}) or {}).get('updated') or '')[:16]
# 开赛时间：_fetch_match_times.py 产出 match_times.json（网易竞彩赛程，含 matchTime）
_MT = _load_json_soft('match_times.json', {}) or {}
MT = _MT.get('times') or {}
_MT_DATE = _MT.get('date') or ''
# 红彩「数据」tab：_fetch_hongcai.py 产出 hongcai.json
# （统计对比 / 盘路赢盘 / 进球时段 / 裁判执法 / 伤停 / 赛前分析）
_HC = _load_json_soft('hongcai.json', {}) or {}
HC = (_HC.get('matches') or {}) if (_HC.get('date') or '') == TODAY else {}
HC_AT = (_HC.get('updated') or '')[:16]


def _ensure_side_data():
    """阵容/伤停/天气数据缺失或过期时自动抓一次（不阻断出报告）。

    挂在报告生成入口而非流水线，是因为这些源都要用 _calc_result.json 的当日对阵，
    必须排在 _calc_engine.py 之后；放在这里任何出报告的流程都会自动带上。
    顺序：阵容（覆盖最广，含各国联赛与欧战）→ 香港赛马会简报（补日韩/沙特等无阵容源的赛事）
          → 天气 → 德甲/荷甲伤停（补阵容源没覆盖的场次）→ 开赛时间。
    """
    import subprocess
    import sys as _sys
    jobs = []
    if _LIN_DATE != TODAY:
        jobs.append(('阵容与伤停', '_fetch_lineups.py', []))
    if _HKJ_DATE != TODAY:
        jobs.append(('香港赛马会简报', '_fetch_hkjc.py', []))
    if (_WEA.get('date') or '') != TODAY:
        jobs.append(('天气', '_fetch_weather.py', []))
    if (INJ_AT[:10] or '') != datetime.date.today().isoformat():
        jobs.append(('伤停补充', '_fetch_injuries.py', []))
    if _MT_DATE != TODAY:
        jobs.append(('开赛时间', '_fetch_match_times.py', ['--date', TODAY]))
    if (_HC.get('date') or '') != TODAY:
        jobs.append(('红彩数据', '_fetch_hongcai.py', []))
    for tag, script, extra in jobs:
        try:
            r = subprocess.run([_sys.executable, script] + list(extra), capture_output=True,
                               text=True, timeout=420)
            tail = (r.stdout or '').strip().splitlines()
            msg = next((x for x in tail if x.startswith('[')), tail[0] if tail else '')
            msg = msg or (r.stderr or '')[:120]
            print(f'  [赛前信息] {tag}：{msg}')
        except Exception as e:
            print(f'  [赛前信息] {tag} 抓取失败（用已有数据继续）：{type(e).__name__}')


_ensure_side_data()
_w = _load_json_soft('weather.json', {}) or {}
WEA = _w.get('matches') or WEA
WEA_AT = (_w.get('updated') or '')[:16] or WEA_AT
_i = (_load_json_soft('injuries.json', {}) or {})
INJ = _i.get('teams') or INJ
INJ_AT = (_i.get('updated') or '')[:16] or INJ_AT
_L2 = _load_json_soft('lineups.json', {}) or {}
LIN = _L2.get('matches') or LIN
LIN_AT = (_L2.get('updated') or '')[:16] or LIN_AT
_H2 = _load_json_soft('hkjc.json', {}) or {}
HJ = _H2.get('matches') or HJ
HKJ_AT = (_H2.get('updated') or '')[:16] or HKJ_AT
_M2 = _load_json_soft('match_times.json', {}) or {}
# 日期不符一律丢弃：编号每周复用（周四001 每周都有一场），跨日脏数据会把时间挂错场
MT = (_M2.get('times') or MT) if (_M2.get('date') or '') == TODAY else {}
MT_AT = (_M2.get('updated') or '')[:16] if (_M2.get('date') or '') == TODAY else ""
_HC2 = _load_json_soft('hongcai.json', {}) or {}
if (_HC2.get('date') or '') == TODAY:
    HC = _HC2.get('matches') or HC
    HC_AT = (_HC2.get('updated') or '')[:16] or HC_AT


def kickoff_of(num):
    """按比赛编号取开赛时间文案（同日 HH:MM / 次日 HH:MM），无数据返回空串。"""
    rec = MT.get(num) or {}
    return rec.get('label') or ""

# ---------- 引擎 B：独立比分引擎（双方进球联合分布）----------
# 三套引擎分工（互不影响，各自建模、各自参数、各自可单独回放）：
#   引擎 A 胜平负 → _calc_engine.py 的 prob / 让球盘（本报告 4.1 节）
#   引擎 B 比分   → score_engine.py 的联合分布（本报告 4.2 节与逐场卡片比分区）
#   引擎 C 两档   → selection_algo.py 的比分精选 / 大胆档
try:
    import score_engine as SE
    _SE = SE.engine_asof(TODAY)
    _SCORE = {}
    for _m in MATCHES:
        _k = '%s_%s' % (_m.get('home') or '', _m.get('away') or '')
        try:
            _SCORE[_k] = _SE.predict(_m)
        except Exception:
            _SCORE[_k] = None
    _n_ok = sum(1 for v in _SCORE.values() if v)
    print('  [引擎B·比分] 评级球队 %d 支 / 输出 %d 场' % (len(_SE.teams), _n_ok))
except Exception as _e:
    SE = None
    _SCORE = {}
    print('  [引擎B·比分] 不可用:', _e)


def score_pred(m):
    """本场比分预测（引擎 B 独立输出；不可用时返回 None，页面回退到引擎 A 口径）。"""
    return _SCORE.get('%s_%s' % (m.get('home') or '', m.get('away') or ''))


def _pub_head(m, cells=None):
    """发布首选比分（以快照 `headline` 为准 —— 它由按日统一分配的口径算出）。

    cells 给定时，概率百分比取该列表里的值（保持表格数字与自己的分布一致）；
    快照没有 headline 时才现算（此时按元素自带的 mkt 走新口径）。
    """
    hl = m.get('headline') or {}
    s = hl.get('score')
    if s:
        if cells:
            p = next((t.get('prob') for t in cells if t.get('score') == s), None)
            if p is not None:
                return s, p
        return s, hl.get('prob')
    if cells:
        return SA.headline_pick(cells, SA.direction_key(m))
    return hit_pick(m)


def head_score(m):
    """头条比分 = 发布首选（快照 headline 为准），不可用时回退引擎 B → 引擎 A。"""
    sp = score_pred(m)
    if sp and sp.get('top_scores'):
        return _pub_head(m, sp['top_scores'])
    return hit_pick(m)

# 合并采集数据中的 H2H 明细（history 表用）
H2H = {}
for i in range(1, 7):
    try:
        b = json.load(open(f'_data_batch{i}.json', encoding='utf-8'))
        for m in b['matches']:
            H2H[m['matchNumStr']] = m.get('h2h') or []
    except FileNotFoundError:
        pass
# 回退：当日 matches_data.json 内自算 H2H（results_data 标定库推导）
try:
    _md = json.load(open('scripts/matches_data.json', encoding='utf-8'))
    for m in _md.get('matches', []):
        if m['matchNumStr'] not in H2H or not H2H[m['matchNumStr']]:
            if m.get('h2h'):
                H2H[m['matchNumStr']] = m['h2h']
except FileNotFoundError:
    pass


# ---------- 两队在本赛事（league）的近期战绩：H2H 为空时的替代展示 ----------
# 数据：results_data.json（官方赛果库，2025-12-31 起），按 (球队, 赛事) 取最近 5 场。
# 用途：欧冠/解放者杯这类跨赛季赛事，两队可能多年没碰过（H2H 为空），
# 与其只写「数据不足」，不如看双方各自在该赛事的近况。
def _load_league_form(limit=5):
    idx = {}
    try:
        _res = json.load(open('results_data.json', encoding='utf-8'))
    except FileNotFoundError:
        return idx
    for key, v in _res.items():
        lg = v.get('league') or ''
        mm = re.match(r'(\d+)\s*[:-]\s*(\d+)', v.get('fullScore') or '')
        if not (lg and mm):
            continue
        hg, ag = int(mm.group(1)), int(mm.group(2))
        for side in ('home', 'away'):
            t = v.get(side)
            if not t:
                continue
            gf, ga = (hg, ag) if side == 'home' else (ag, hg)
            idx.setdefault((t, lg), []).append(
                {'date': str(key)[:10], 'home': v.get('home'), 'away': v.get('away'),
                 'hg': hg, 'ag': ag, 'gf': gf, 'ga': ga})
    for k in list(idx):
        idx[k].sort(key=lambda x: x['date'], reverse=True)
        idx[k] = idx[k][:limit]
    return idx


LG_FORM = _load_league_form()

# ---------- 球队历史底蕴档案（展示层，不参与概率计算）----------
# 数据：club_pedigree.json（联网核查的荣誉档案）
# 说明：荣誉属公开慢变量，已被市场赔率与长期战绩定价；此处仅作定性背景展示。
def _find(name):
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, name), os.path.join(here, '..', name), name,
              os.path.join(here, 'tools', 'prediction', name)):
        if os.path.exists(p):
            return p
    return None


_p = _find('club_pedigree.json')
PED = json.load(open(_p, encoding='utf-8')).get('teams', {}) if _p else {}

# 俱乐部所属国（底蕴表的「本国」需注明是哪一国）
_COUNTRY = {
    '皇马': '西班牙', '比利亚雷': '西班牙', '贝蒂斯': '西班牙',
    '国际米兰': '意大利', '多特蒙德': '德国', '里尔': '法国', '波尔图': '葡萄牙',
    '布鲁日': '比利时', '雅典AEK': '希腊', 'LASK林茨': '奥地利',
    '蔚山现代': '韩国', '首尔FC': '韩国', '奈梅亨': '荷兰', 'SBV精英': '荷兰',
    '胡巴卡德': '沙特', '吉达国民': '沙特', '弗鲁米嫩': '巴西', '普拉滕斯': '阿根廷',
    '帕梅拉斯': '巴西', '维京': '挪威', '里斯本': '葡萄牙',
    '曼城': '英格兰', '维拉': '英格兰', '南安普敦': '英格兰', '斯旺西': '英格兰',
    '桑德兰': '英格兰', '赫尔城': '英格兰', '阿森纳': '英格兰', '切尔西': '英格兰',
    '诺丁汉': '英格兰', '纽卡斯尔': '英格兰', '利物浦': '英格兰', '热刺': '英格兰',
    '水晶宫': '英格兰', '利兹联': '英格兰', '布伦特': '英格兰', '西汉姆联': '英格兰',
    '富勒姆': '英格兰', '伯恩茅斯': '英格兰', '埃弗顿': '英格兰', '狼队': '英格兰',
    '伯恩利': '英格兰',
}

# 杯赛/赛会制赛事：队名旁的排名不写「联赛第」，写「第 N」
_CUP_LGS = ('欧冠', '欧罗巴', '欧协联', '欧会杯', '解放者杯', '亚冠精英', '亚冠乙',
            '欧国联', '国际赛', '世预赛', '世界杯', '欧洲杯', '亚洲杯23',
            '亚运男足', '亚运女足', '欧超杯', '英社区盾')

# 用联赛名单把常见俱乐部的所属国补齐（同一份别名表，zh 别名 → 国家）
_SLUG_COUNTRY = {
    'premier-league': '英格兰', 'championship': '英格兰', 'laliga': '西班牙',
    'serie-a': '意大利', 'bundesliga': '德国', 'ligue-1': '法国',
    'eredivisie': '荷兰', 'pro-league': '比利时', 'super-lig': '土耳其',
}


def _load_country():
    m = dict(_COUNTRY)
    try:
        import _fetch_lineups as FL
        for slug, block in (getattr(FL, '_RAW_TEAMS', {}) or {}).items():
            c = _SLUG_COUNTRY.get(slug)
            if not c:
                continue
            for tok in str(block).split():
                parts = tok.split('=')
                for zh in parts[:-1]:
                    m.setdefault(zh, c)
    except Exception:
        pass
    return m


COUNTRY = _load_country()

OLD = open('_old_0905.html', encoding='utf-8').read()
CSS = re.search(r'<style>.*?</style>', OLD, re.S).group(0)
# 追加：队名右下角排名小字（CSS 变量兜底，兼容浅/深色）
CSS += '''
<style>
  .match-teams .team-rank { display: block; font-size: 0.62rem; font-weight: 400; line-height: 1.1;
    color: var(--muted, #7a8ba0); margin-top: 0.18rem; text-align: right; opacity: 0.9; bottom: auto; }
  /* 开赛时间：紧跟在日期之后，弱化处理，不与日期争夺视觉权重 */
  .card-header .kickoff, .match-time .kickoff {
    display: inline-block; margin-left: 0.32rem; padding: 0.02rem 0.34rem; border-radius: 0.28rem;
    background: rgba(47,125,224,0.14); color: var(--accent, #2f7de0); font-weight: 600;
    font-size: 0.72rem; line-height: 1.5; font-variant-numeric: tabular-nums; white-space: nowrap; }
  .league-tbl { width:100%; border-collapse:collapse; font-size:0.8rem; margin-top:0.35rem; }
  .league-tbl th, .league-tbl td { border-bottom:1px solid rgba(128,128,128,0.22); padding:0.3rem 0.45rem; text-align:left; white-space:nowrap; }
  .league-tbl th { color:var(--muted,#7a8ba0); font-weight:600; font-size:0.72rem; }
  .league-note { font-size:0.76rem; color:var(--muted,#7a8ba0); margin:0.45rem 0 0; line-height:1.55; }
  .league-tbl.standings { display:block; overflow-x:auto; }
  .league-tbl.standings td:nth-child(2) { white-space:nowrap; }
  .league-tbl.standings tr.zone-eu td { background:rgba(46,160,67,0.13); }
  .league-tbl.standings tr.zone-rel td { background:rgba(220,60,60,0.12); }
  .league-tbl.standings td.pts { font-weight:700; }
  .league-impact { margin-top:0; }
  .league-impact .impact-title { font-size:0.74rem; font-weight:700; color:var(--muted,#7a8ba0); margin-bottom:0.3rem; }
  .league-impact .impact-row { font-size:0.8rem; line-height:1.75; }
  .league-impact .impact-row b { color:var(--accent,#2f7de0); }
  .league-src { font-size:0.72rem; color:var(--muted,#7a8ba0); margin-bottom:0.4rem; }
  .h4-sub { font-weight:400; font-size:0.78rem; color:var(--muted,#7a8ba0); }
  /* ---------- 表格对齐统一：列名与数据一律水平居中 ----------
     基线 CSS 里 thead th 是 text-align:left，数字列只有零星 inline 居中，
     左对齐会在窄列右侧留下大块空白、各表观感不一致。
     下面三条同选择器覆盖 + 类选择器提权，压过 .league-tbl / .parlay-table 的 left。
     唯一的例外是长文本列（说明/理由/逐腿明细），居中会把一句话拆成居中碎行，
     用 .cell-left 显式保持左对齐。 */
  table th, table td { text-align: center; }
  /* 表头不折行：只给窄列的串关表与积分榜，其余表（如 4.2 十一列）
     保留可折行，否则整表会被表头撑宽、桌面端出现横向滚动条 */
  .parlay-table th, .league-tbl th { white-space: nowrap; }
  .league-tbl th, .league-tbl td { text-align: center; }
  .parlay-table th, .parlay-table td { text-align: center; }
  table th.cell-left, table td.cell-left { text-align: left; }
  table td.num, table th.num { font-family:monospace; font-variant-numeric:tabular-nums; }
  /* 概率数值统一渲染：同一字形/字号/内边距，仅按可信度分色（高/中/弱） */
  .pct { display:inline-block; padding:0.06rem 0.32rem; border-radius:3px;
    font-family:monospace; font-size:0.72rem; font-weight:600; line-height:1.35;
    white-space:nowrap; letter-spacing:0; }
  .pct-hi  { background:rgba(42,157,143,0.14); color:var(--win,#2a9d8f); }
  .pct-mid { background:rgba(244,162,97,0.16); color:var(--draw,#e76f51); }
  .pct-lo  { background:rgba(128,128,128,0.10); color:var(--muted,#7a8ba0); }
  /* 今日两榜：列宽按内容分配，与「前日回顾」表的疏密保持一致（编号列不吞富余宽度）；
     窄屏交回自动布局，避免百分比列把文字压成竖排 */
  @media (min-width: 760px) {
    .pick-tbl th:nth-child(1) { width:15%; }
    .pick-tbl th:nth-child(2) { width:21%; }
    .pick-tbl th:nth-child(3) { width:10%; }
    .pick-tbl th:nth-child(4) { width:19%; }
    .pick-tbl th:nth-child(5) { width:9%; }
    .pick-tbl th:nth-child(6) { width:10%; }
    .pick-tbl th:nth-child(7) { width:7%; }
    .pick-tbl th:nth-child(8) { width:9%; }
    .pick-tbl.bold-tbl th:nth-child(3) { width:17%; }
    .pick-tbl.bold-tbl th:nth-child(4) { width:19%; }
    .pick-tbl.bold-tbl th:nth-child(5) { width:19%; }
    .pick-tbl.bold-tbl th:nth-child(6) { width:7%; }
  }
  /* 无交锋记录时的替代块：两队各自在本赛事的近期战绩，桌面双栏 / 窄屏单栏 */
  .form-note { font-size:0.8rem; color:var(--muted,#7a8ba0); margin:0.2rem 0 0.4rem; line-height:1.6; }
  .form-grid { display:grid; grid-template-columns:1fr 1fr; gap:0.7rem; margin-top:0.3rem; }
  .form-block { min-width:0; }
  .form-title { font-size:0.8rem; font-weight:700; color:var(--accent,#2f7de0); margin-bottom:0.25rem; }
  .form-tbl { width:100%; font-size:0.78rem; }
  .form-tbl td, .form-tbl th { padding:0.26rem 0.3rem; }
  .form-empty { font-size:0.78rem; color:var(--muted,#7a8ba0); margin:0.2rem 0 0; }
  @media (max-width: 640px) {
    /* 1fr 的 min-content 下限会让 4 列战绩表把卡片撑破 */
    .form-grid { grid-template-columns: minmax(0, 1fr); }
    .form-block { overflow-x: auto; }
    .form-tbl th, .form-tbl td { padding: 0.2rem 0.2rem; font-size: 0.72rem; }
    /* 移动端表格宽度按内容（max-content）而定，不再被容器压成逐字竖排；
       4~5 列的表仍撑满容器不滚动，列多的表才出现横滑；min-width:100% 让窄表不缩成一条 */
    .table-wrap > table { width: max-content; min-width: 100%; white-space: nowrap; }
    .table-wrap > table th, .table-wrap > table td {
      padding: 0.18rem 0.3rem; font-size: 0.72rem; }
    .table-wrap td.cell-left, .table-wrap th.cell-left { white-space: normal; }
    /* 跨列的分组标题行（「第2档（其余高置信场次）」）必须能折行，否则被 nowrap 裁掉半句 */
    .table-wrap > table td[colspan], .table-wrap > table th[colspan] { white-space: normal; }
    /* 串关表不在 .table-wrap 内，5 列 + 长组合文本在 360px 下会顶出 8px */
    .parlay-section { overflow-x: auto; }
    .parlay-table { font-size: 0.76rem; }
    .parlay-table th, .parlay-table td { padding: 0.4rem 0.42rem; }
  }
  /* 形势分析：三种结果改为对齐的三列小卡，避免半宽栏里内联折行错落 */
  .sit-block { margin:0.15rem 0 0.45rem; padding:0.1rem 0 0.15rem 0.5rem;
    border-left:2px solid rgba(52,122,252,0.35); }
  .sit-row { font-size:0.76rem; line-height:1.65; }
  .sit-side { margin-bottom:0.42rem; }
  .sit-side:last-of-type { margin-bottom:0.18rem; }
  .sit-side-h { display:flex; align-items:baseline; flex-wrap:wrap; gap:0.2rem 0.45rem;
    font-size:0.76rem; line-height:1.5; }
  .sit-team { font-weight:700; color:var(--accent,#2f7de0); }
  .sit-now { color:var(--muted,#7a8ba0); }
  .sit-row .sit-team { margin-right:0.3rem; }
  .sit-row .sit-now { margin-right:0.4rem; }
  .sit-gap { font-size:0.66rem; padding:0.02rem 0.3rem; border-radius:999px;
    background:rgba(128,128,128,0.09); color:var(--muted,#7a8ba0); white-space:nowrap;
    font-variant-numeric:tabular-nums; }
  .sit-gap.up { color:#1f7a4d; background:rgba(46,160,90,0.13); }
  .sit-gap.down { color:#a3252f; background:rgba(220,53,69,0.11); }
  .sit-results { display:grid; grid-template-columns:repeat(3,minmax(0,1fr));
    gap:0.3rem; margin-top:0.25rem; }
  .sit-r { min-width:0; display:flex; flex-direction:column; gap:0.01rem;
    padding:0.2rem 0.32rem; border:1px solid rgba(128,128,128,0.18);
    border-radius:5px; background:rgba(52,122,252,0.035); }
  .sit-rl { font-size:0.66rem; color:var(--muted,#7a8ba0); letter-spacing:0.05em; }
  .sit-rp { font-size:0.78rem; font-weight:700; color:var(--accent3,#e07a2f);
    font-variant-numeric:tabular-nums; white-space:nowrap; }
  .sit-rr { font-size:0.72rem; line-height:1.3; }
  .sit-rw { font-size:0.65rem; color:var(--muted,#7a8ba0); line-height:1.25; }
  .sit-item { display:inline-block; margin-right:0.6rem; }
  .sit-item b { color:var(--accent3,#e07a2f); }
  @media (max-width: 640px) {
    .sit-results { gap:0.2rem; }
    .sit-r { padding:0.16rem 0.2rem; }
    .sit-rp { font-size:0.72rem; }
    .sit-rr { font-size:0.68rem; }
  }
  /* 比赛时段天气（Open-Meteo）：适宜淡绿、需留意橙、恶劣红 */
  .wx-chip { display:inline-block; margin-left:0.45rem; padding:0.06rem 0.42rem;
    border:1px solid rgba(0,0,0,0.1); border-radius:999px; background:rgba(0,0,0,0.03);
    font-size:0.72rem; line-height:1.5; color:var(--muted,#7a8ba0); white-space:nowrap; }
  .wx-chip.wx-ok { color:#1f7a4d; border-color:rgba(46,160,90,0.32); background:rgba(46,160,90,0.13); }
  .wx-chip.wx-warn { color:#8a5a00; border-color:rgba(200,140,0,0.35); background:rgba(255,193,7,0.13); }
  .wx-chip.wx-bad { color:#a3252f; border-color:rgba(200,50,60,0.35); background:rgba(220,53,69,0.11); }
  /* 数据对比：六项核心指标的双向条（左主右客），只留势能差异 */
  .cmp-list { margin:0.15rem 0 0.35rem; display:grid; gap:0.34rem; }
  .cmp-item { display:grid; grid-template-columns:3.2rem 1fr 3.2rem; align-items:center;
    gap:0.45rem; }
  .cmp-k { grid-column:2; grid-row:1; text-align:center; font-size:0.72rem;
    color:var(--muted,#7a8ba0); letter-spacing:0.02em; }
  .cmp-v { font-size:0.8rem; font-variant-numeric:tabular-nums; color:var(--muted,#7a8ba0); }
  .cmp-v.h { text-align:right; }
  .cmp-v.a { text-align:left; }
  .cmp-v.on { font-weight:700; }
  .cmp-v.h.on { color:var(--home,#457b9d); }
  .cmp-v.a.on { color:var(--away,#e76f51); }
  .cmp-track { grid-column:1 / -1; grid-row:2; display:flex; height:7px; border-radius:4px;
    overflow:hidden; background:rgba(0,0,0,0.05); }
  .cmp-track i { display:block; height:100%; }
  .cmp-track .l { background:var(--home,#457b9d); margin-left:auto; }
  .cmp-track .r { background:var(--away,#e76f51); }
  .cmp-note { font-size:0.8rem; line-height:1.7; color:var(--ink,#1a1a2e); margin:0.15rem 0 0.35rem; }
  /* 进球时段：六段热力条，深浅表示占比 */
  .gd-list { margin:0.15rem 0 0.3rem; display:grid; gap:0.26rem; }
  .gd-row { display:grid; grid-template-columns:4.6rem 1fr; align-items:center; gap:0.5rem; }
  .gd-team { font-size:0.76rem; color:var(--muted,#7a8ba0); text-align:right;
    white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .gd-cells { display:grid; grid-template-columns:repeat(6,1fr); gap:2px; }
  .gd-cell { border-radius:4px; text-align:center; font-size:0.68rem; line-height:1.5;
    padding:0.14rem 0; font-variant-numeric:tabular-nums; color:var(--ink,#1a1a2e);
    font-weight:600; }
  .gd-cell.h { background:rgba(69,123,157,var(--a)); }
  .gd-cell.a { background:rgba(231,111,81,var(--a)); }
  .gd-axis { display:grid; grid-template-columns:repeat(6,1fr); gap:2px;
    font-size:0.66rem; color:var(--muted,#7a8ba0); text-align:center; }
  .gd-axis span:first-child { text-align:left; }
  .gd-axis span:last-child { text-align:right; }
  /* 盘路走势：两队各一条赢盘率，够看出倾向 */
  .dish-list { margin:0.15rem 0 0.3rem; display:grid; gap:0.3rem; }
  .dish-row { display:grid; grid-template-columns:6.6rem 1fr; align-items:center; gap:0.5rem; }
  .dish-team { font-size:0.78rem; color:var(--ink,#1a1a2e); white-space:nowrap;
    overflow:hidden; text-overflow:ellipsis; }
  .dish-track { display:flex; gap:0.5rem; align-items:center; }
  .dish-bar { flex:1; height:7px; border-radius:4px; background:rgba(0,0,0,0.05);
    overflow:hidden; }
  .dish-bar i { display:block; height:100%; background:var(--home,#457b9d); }
  .dish-row.away .dish-bar i { background:var(--away,#e76f51); }
  .dish-v { font-size:0.74rem; color:var(--muted,#7a8ba0); font-variant-numeric:tabular-nums;
    white-space:nowrap; }
  /* 子板块：标题与内容同框，避免各段挤在一起看不出分组 */
  .sub-box { background: var(--bg2, #fff); border: 1px solid var(--rule, #dee2e6);
    border-radius: 10px; padding: 0.85rem 1rem 0.75rem; margin: 0.9rem 0; }
  .sub-box > h4 { margin: 0 0 0.6rem; padding-left: 0.5rem;
    border-left: 3px solid var(--home, #457b9d); }
  .sub-box > h4 + * { margin-top: 0; }
  .sub-box > *:last-child { margin-bottom: 0; }
  /* 窄屏兜底：没有 overflow 的 .table-wrap 会让多列表格把中文压成竖排单字，
     行高随之暴涨（2026-11-07 实测单卡片 4300px、整页 18 万 px） */
  .table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .sub-box .table-wrap { margin-bottom: 0; }
  /* 比分与方向预测：两行内收完 */
  .prediction { background: var(--bg2, #fff); border: 1px solid var(--rule, #dee2e6);
    border-radius: 10px; padding: 0.8rem 1rem 0.85rem; margin: 0.9rem 0; }
  .prediction .pred-title { display: flex; align-items: center; flex-wrap: wrap; gap: 0.4rem 0.55rem; }
  .prediction .pred-dir { font-size: 0.74rem; font-weight: 600; color: var(--home, #457b9d);
    background: rgba(69,123,157,0.12); border-radius: 999px; padding: 0.05rem 0.5rem;
    letter-spacing: 0; text-transform: none; }
  .prediction .pred-main { display: flex; align-items: center; flex-wrap: wrap;
    gap: 0.4rem 0.55rem; margin-top: 0.55rem; }
  .prediction .pred-item { display: inline-flex; align-items: center; gap: 0.4rem;
    background: var(--bg, #f0f2f5); border-radius: 8px; padding: 0.28rem 0.6rem; }
  .prediction .pred-k { font-size: 0.72rem; color: var(--muted, #6c757d); }
  .prediction .pred-score { font-family: 'SFMono-Regular', Consolas, monospace; font-size: 1.05rem;
    font-weight: 700; color: var(--ink, #1a1a2e); background: none; border: none;
    padding: 0; border-radius: 0; }
  .prediction .pred-score.sm { font-size: 0.9rem; }
  .prediction .pred-v { font-size: 0.86rem; font-weight: 700; color: var(--ink, #1a1a2e); }
  .prediction .pred-note { margin-top: 0.45rem; font-size: 0.74rem; color: var(--muted, #6c757d); }
  .prediction .pred-row { margin: 0.45rem 0 0; }
  .prediction .pred-value { font-family: inherit; font-size: 0.8rem; font-weight: 600;
    color: var(--ink, #1a1a2e); }
  .prediction .pred-label { font-size: 0.74rem; }
  .prediction .tag { font-size: 0.72rem; }
  /* 结构化伤停名单：主客各一行，队名左对齐 */
  .inj-block { margin:0 0 0.5rem; }
  .inj-row { display:flex; gap:0.5rem; font-size:0.84rem; line-height:1.62; padding:0.12rem 0; }
  .inj-team { flex:0 0 auto; font-weight:700; color:var(--ink,#1a1a2e); }
  .inj-list { color:var(--muted,#7a8ba0); min-width:0; }
  .inj-list b { color:#a3252f; font-weight:700; }
  .inj-fm { font-style:normal; font-weight:600; font-size:0.72rem; color:var(--accent,#2f7de0);
    background:rgba(47,125,224,0.09); border-radius:4px; padding:0.02rem 0.28rem;
    margin-left:0.28rem; vertical-align:1px; }
  .inj-xi { margin:0.1rem 0 0.18rem; }
  .inj-xi > summary { cursor:pointer; font-size:0.74rem; color:var(--accent,#2f7de0);
    list-style:none; padding:0.05rem 0; }
  .inj-xi > summary::-webkit-details-marker { display:none; }
  .inj-xi > summary::before { content:'▸ '; }
  .inj-xi[open] > summary::before { content:'▾ '; }
  .inj-xi-in { font-size:0.76rem; color:var(--muted,#7a8ba0); line-height:1.7;
    padding:0.1rem 0 0.15rem 0.6rem; }
  .inj-src { font-size:0.72rem; color:var(--muted,#7a8ba0); opacity:0.85; margin-top:0.15rem; }
  /* 赛前情报：公开新闻标题+来源+摘要 */
  .intel-list { display:flex; flex-direction:column; gap:0.45rem; }
  .intel-item { font-size:0.84rem; line-height:1.62; }
  .intel-t { font-size:0.84rem; font-weight:700; line-height:1.6; }
  .intel-t a { color:var(--ink,#1a1a2e); text-decoration:none; }
  .intel-t a:hover { color:var(--accent,#2f7de0); text-decoration:underline; }
  .intel-src { font-size:0.7rem; font-weight:400; color:var(--muted,#7a8ba0);
               margin-left:0.4rem; opacity:0.85; }
  .intel-s { font-size:0.79rem; color:var(--muted,#7a8ba0); line-height:1.65; margin-top:0.1rem; }
  @media (max-width: 640px) {
    .inj-row { display:block; } .inj-team { display:block; }
    /* 六段轴标签在窄屏会互相压住，缩字并收紧间距 */
    .gd-axis { font-size:0.54rem; gap:0; }
    .gd-cell { font-size:0.62rem; padding:0.12rem 0; }
    .gd-team { font-size:0.7rem; }
    .gd-row { grid-template-columns:3.6rem 1fr; gap:0.35rem; }
    .cmp-item { grid-template-columns:2.9rem 1fr 2.9rem; gap:0.3rem; }
    .dish-row { grid-template-columns:4.6rem 1fr; gap:0.35rem; }
    .dish-v { font-size:0.7rem; }
    /* 窄屏天气 chip 独占一行，避免 nowrap 把卡片撑破 */
    .wx-chip { flex:1 0 100%; margin-left:0; white-space:normal; }
    /* 1fr 的 min-content 下限会让三格赔率在 420px 撑破卡片，改用 minmax(0,1fr) */
    .odds-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .insight-grid { grid-template-columns: 1fr; }
  }
  .sit-line, .sit-near { font-size:0.74rem; color:var(--muted,#7a8ba0);
    line-height:1.6; margin-top:0.05rem; }
  .sit-zone { font-size:0.74rem; color:var(--muted,#7a8ba0); line-height:1.6;
    margin-bottom:0.35rem; padding-bottom:0.25rem;
    border-bottom:1px dashed rgba(128,128,128,0.3); }
  .sit-zone b { color:var(--accent3,#e07a2f); }
  .sit-note { font-size:0.74rem; color:var(--muted,#7a8ba0); line-height:1.6;
    margin-bottom:0.35rem; }
  /* 积分榜板块：卡片占满宽度，内部左右分栏（左=完整积分榜表格，右=形势分析）。
     榜单仍是完整表格（名次/队名/赛/胜平负/进失/积分全部直读），
     页面高度靠「并排」而不是「折叠/压缩」来控制。 */
  /* grid 项默认 min-width:auto，会被内部 520px 保底的积分榜表撑到 556px，撑破窄屏 */
  .league-overview-grid { grid-template-columns: minmax(0, 1fr); }
  .league-card { min-width: 0; }
  .lg-split { display:grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
    gap:0.5rem 1.2rem; align-items:start; margin-top:0.5rem; }
  .lg-col { min-width:0; }
  .col-h { font-size:0.72rem; font-weight:700; letter-spacing:0.05em;
    color:var(--accent,#2f7de0); padding-bottom:0.2rem; margin-bottom:0.3rem;
    border-bottom:1px solid rgba(52,122,252,0.3); }
  .std-scroll { overflow-x:auto; }
  table.std-main { display:table !important; width:100%; margin-top:0; font-size:0.74rem;
    white-space:nowrap; line-height:1.4; }
  table.std-main th, table.std-main td { padding:0.2rem 0.38rem; }
  table.std-main th { font-size:0.68rem; }
  table.std-main tr.z1 td { background:rgba(46,160,67,0.13); }
  table.std-main tr.z2 td { background:rgba(224,122,47,0.13); }
  table.std-main tr.z3 td { opacity:0.62; }
  table.std-main tr.hi td { background:rgba(52,122,252,0.15); color:var(--accent,#2f7de0);
    font-weight:700; opacity:1; }
  table.std-main td.pts { font-weight:700; }
  .std-legend { font-size:0.7rem; color:var(--muted,#7a8ba0); margin-top:0.3rem; line-height:1.6; }
  .std-grp { display:grid; grid-template-columns:1fr; gap:0.6rem; }
  .std-grp-block { min-width:0; padding:0.45rem 0.5rem 0.5rem;
    border:1px solid rgba(128,128,128,0.16); border-radius:7px;
    background:rgba(255,255,255,0.32); }
  .std-grp-block .gname { font-size:0.72rem; font-weight:700; color:var(--ink,#1a1a2e);
    letter-spacing:0.02em; margin:0.04rem 0 0.3rem; padding-left:0.36rem;
    border-left:3px solid var(--accent,#e63946); line-height:1.45; }
  table.std-main tr:first-child th { background:rgba(128,128,128,0.07); }
  details.std-full { margin-top:0.45rem; }
  details.std-full > summary { cursor:pointer; font-size:0.74rem; color:var(--accent,#2f7de0); }
  details.std-full[open] > summary { margin-bottom:0.3rem; }
  @media (max-width: 900px) { .lg-split { grid-template-columns:1fr; } }
  @media (max-width: 560px) {
    table.std-main { font-size:0.68rem; }
    table.std-main th, table.std-main td { padding:0.14rem 0.18rem; }
  }
  /* 历史交锋：汇总行 + 逐场表（对齐网易交锋战绩版式） */
  .h2h-cols { display:grid; grid-template-columns:repeat(2,minmax(0,1fr));
    gap:0.6rem; margin:0 0 0.6rem; }
  .h2h-col { background:var(--bg,#f0f2f5); border-radius:8px; padding:0.55rem 0.7rem; }
  .h2h-col-h { display:flex; align-items:baseline; justify-content:space-between; gap:0.4rem;
    font-size:0.78rem; font-weight:700; color:var(--ink,#111); }
  .h2h-col-h span { font-size:0.7rem; font-weight:400; color:var(--muted,#7a8ba0); white-space:nowrap; }
  .h2h-wdl { font-size:0.78rem; color:var(--muted,#7a8ba0); margin-top:0.12rem; }
  .h2h-wdl b { font-size:1.05rem; font-variant-numeric:tabular-nums; margin:0 0.08rem; }
  .h2h-wdl b.w { color:var(--win,#2a9d8f); }
  .h2h-wdl b.d { color:var(--draw,#f4a261); }
  .h2h-wdl b.l { color:var(--loss,#e63946); }
  .h2h-col-sub { font-size:0.72rem; color:var(--muted,#7a8ba0); margin-top:0.1rem; }
  tr.h2h-grp td { background:rgba(128,128,128,0.10); font-size:0.72rem; font-weight:700;
    color:var(--muted,#7a8ba0); text-align:left !important; padding:0.25rem 0.45rem !important; }
  table.h2h-t th, table.h2h-t td { text-align:center; }
  table.h2h-t th { white-space:nowrap; }
  table.h2h-t th.lg, table.h2h-t td.lg { text-align:left; }
  table.h2h-t td:nth-child(2) { color:var(--muted,#7a8ba0); font-variant-numeric:tabular-nums; white-space:nowrap; }
  table.h2h-t th:nth-child(3) { width:46%; }
  table.h2h-t .vs { display:inline-flex; align-items:center; gap:0.45rem; width:100%; }
  table.h2h-t .vs .th, table.h2h-t .vs .ta {
    flex:1; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
  table.h2h-t .vs .th { text-align:right; }
  table.h2h-t .vs .ta { text-align:left; }
  table.h2h-t .vs .sc { flex:0 0 3.4em; text-align:center; font-weight:700;
    color:var(--ink,#111); font-variant-numeric:tabular-nums; }
  @media (max-width: 560px) {
    table.h2h-t { font-size:0.7rem; }
    table.h2h-t th.lg, table.h2h-t td.lg { display:none; }
    table.h2h-t th:nth-child(3) { width:auto; }
    table.h2h-t .vs { gap:0.22rem; }
    table.h2h-t .vs .th, table.h2h-t .vs .ta { overflow:visible; text-overflow:clip; }
    table.h2h-t .vs .sc { flex:0 0 2.7em; }
    .h2h-cols { grid-template-columns:1fr; gap:0.4rem; }
    .h2h-col { padding:0.45rem 0.6rem; }
    tr.h2h-grp td { font-size:0.68rem; }
  }
  /* ---------- 折叠区：原生 details，禁用 JS 也能正常展开 ---------- */
  details.fold { margin:0.8rem 0; border:1px solid rgba(47,125,224,0.24); border-radius:10px;
    background:rgba(47,125,224,0.035); }
  details.fold > summary.fold-sum { display:flex; align-items:center; gap:0.5rem;
    cursor:pointer; list-style:none; user-select:none; padding:0.55rem 0.8rem;
    font-size:0.84rem; color:var(--ink,#1a1a2e); border-radius:10px; }
  details.fold > summary.fold-sum::-webkit-details-marker { display:none; }
  details.fold > summary.fold-sum:hover { background:rgba(47,125,224,0.09); }
  details.fold > summary.fold-sum h3 { margin:0; font-size:0.94rem; font-weight:700;
    color:var(--accent,#2f7de0); }
  details.fold > summary.fold-sum b { font-size:0.82rem; }
  .fold-ico { flex:0 0 auto; color:var(--accent,#2f7de0); font-size:0.78rem;
    transition:transform .15s ease; }
  details.fold[open] > summary.fold-sum .fold-ico { transform:rotate(90deg); }
  .fold-hint { flex:1 1 auto; min-width:0; font-size:0.73rem; font-weight:400;
    color:var(--muted,#7a8ba0); }
  .fold-cta { flex:0 0 auto; font-size:0; background:var(--accent,#2f7de0); color:#fff;
    padding:0.18rem 0.62rem; border-radius:999px; }
  .fold-cta::after { content:'展开'; font-size:0.72rem; font-weight:600; }
  details.fold[open] > summary.fold-sum .fold-cta { background:var(--muted,#7a8ba0); }
  details.fold[open] > summary.fold-sum .fold-cta::after { content:'收起'; }
  .fold-body { padding:0.35rem 0.8rem 0.8rem; border-top:1px solid rgba(47,125,224,0.16); }
  .fold-body > p:first-child { margin-top:0.5rem; }
  details.fold.fold-card { margin:0.55rem 0; }
  details.fold.fold-card > summary.fold-sum { padding:0.38rem 0.65rem; }
  .fold-body .sub-box { margin-bottom:0.5rem; }
  @media (max-width: 640px) {
    details.fold > summary.fold-sum { flex-wrap:wrap; padding:0.45rem 0.6rem; }
    .fold-hint { flex:1 1 100%; order:3; }
  }
  /* 前日回顾用中性灰与主折叠区分；嵌在汇总表折叠内时去掉第二道外框 */
  details.fold.fold-recap { margin:0.7rem 0; border-color:rgba(128,128,128,0.24);
    background:rgba(128,128,128,0.04); }
  details.fold.fold-recap > summary.fold-sum b { color:var(--accent,#2f7de0); }
  .fold-body details.fold.fold-recap { margin:0.5rem 0; border:0; background:none; }
  .fold-body details.fold.fold-recap > summary.fold-sum {
    border:1px dashed rgba(47,125,224,0.3); background:rgba(47,125,224,0.04); }
  /* 第五节联赛折叠与 4.x 折叠条同层同宽，避免被内部宽表格撑出额外宽度 */
  details.fold.fold-league { width:100%; box-sizing:border-box; min-width:0; }
  /* 纯来源 / 图例 / 口径标注一律不展示，只保留数据与结论 */
  .league-src, .inj-src, .std-legend, .parlay-note { display:none !important; }
  @media print {
    details.fold > summary.fold-sum .fold-cta { display:none; }
  }
</style>'''
# 第五节已改为按当日实际联赛动态生成（见 build_league_sec），不再回收旧报告静态段落

# ---------- 回顾/榜单共用：概率与可信度呈现（须在使用点之前定义） ----------
def _numkey(m):
    """按比赛编号自然排序（周三001 < 周三010），不依赖模型打分顺序。
    报告不再输出行序号列，读者直接按编号定位。"""
    s = str(m.get('matchNumStr') or m.get('id') or '')
    mm = re.search(r'(\d+)\s*$', s)
    if not mm:
        return (s, 0)
    return (s[:len(s) - len(mm.group(1))], int(mm.group(1)))


def _conf_tag(p, nd=1, hi=60.0, mid=45.0):
    """把「当时」的概率（百分数）渲染成统一小标签：同一字形/字号/内边距，
    仅按可信度分色（≥hi 高 / mid~hi 中 / <mid 弱）。三档一律带底框，
    避免同一列里「有框 / 裸数字」混排。

    阈值可按盘口档数调整：1X2 三档用默认 60/45；半全场九宫格按 HTFT_HI/HTFT_MID，
    否则 33% 这种「九格里的最高档」会被全数判成弱。
    """
    try:
        f = float(p)
    except Exception:
        return '<span class="pct pct-lo">—</span>'
    if f <= 0:
        return '<span class="pct pct-lo">—</span>'
    txt = f'{f:.{nd}f}%'
    cls = 'pct-hi' if f >= hi else ('pct-mid' if f >= mid else 'pct-lo')
    return f'<span class="pct {cls}">{txt}</span>'


def _star_txt(n):
    try:
        k = int(n)
    except Exception:
        return ''
    return '★' * k if k > 0 else ''


def _conf_bucket(p):
    try:
        f = float(p)
    except Exception:
        return None
    if f <= 0:
        return None
    return '高' if f >= 60 else ('中' if f >= 45 else '弱')


def _dir_grade(p):
    """方向可信度分档 → (词, tag 类, pct 类)。

    阈值与 dir_cred() 完全一致：≥50% 可用 / 40%~50% 慎用 / <40% 别跟。
    概率底色跟词档同色（不用 60/45 那套），避免出现「可用」配橙底。
    「可信度」列必须给词表词，光给概率是「概率」不是「可信度」。
    """
    try:
        f = float(p)
    except Exception:
        return None
    if f <= 0:
        return None
    if f >= 50:
        return ('可用', 'tag-green', 'pct-hi')
    if f >= 40:
        return ('慎用', 'tag-yellow', 'pct-mid')
    return ('别跟', 'tag-red', 'pct-lo')


def _dir_tag(p):
    """方向可信度词标（回顾用，按「当时」倾向概率分档）。"""
    g = _dir_grade(p)
    return f'<span class="tag {g[1]}">{g[0]}</span>' if g else '<span class="tag tag-red">—</span>'


def _dir_cell(p, star=''):
    """方向可信度整格：只给结论词标（可用 / 慎用 / 别跟）。

    概率与当时星级放进 title（悬停可见），不平铺——回顾表列宽有限，
    词标 + 概率 + 五颗星同格会把 ★ 挤成「***」或被裁掉。
    """
    g = _dir_grade(p)
    if not g:
        return '<span class="tag tag-red">—</span>'
    tip = f'当时倾向概率 {float(p):.1f}%'
    if star:
        tip += f' · 当时 {star}'
    return f'<span class="tag {g[1]}" title="{tip}">{g[0]}</span>'


def _dir_bucket(p):
    """与 dir_cred 同阈值的档位键，供命中率分档统计使用。"""
    g = _dir_grade(p)
    return g[0] if g else None


_DIR_BUCKET_LAB = {'可用': '可用≥50%', '慎用': '慎用40~50%', '别跟': '别跟<40%'}


def _conf_split(rec, labs=None):
    """{档位: [命中, 总数]} → 「高 3/4（75%）· 中 2/3 · 弱 1/3」

    labs 可覆盖档位顺序与文案：方向回顾传 _DIR_BUCKET_LAB，
    让分档结论也用「可用 / 慎用 / 别跟」，与列内标签同一套词。
    """
    lab = labs or {'高': '高≥60%', '中': '中45~60%', '弱': '弱<45%'}
    out = []
    for k in lab:
        h, n = rec.get(k, (0, 0))
        if n:
            out.append(f'{lab[k]} {h}/{n}（{h / n * 100:.0f}%）')
    return ' · '.join(out)


# ---------- 中国体育彩票积分榜（主源，2026-11-16 起；覆盖全部联赛，大陆简体队名） ----------
# 数据：sporttery_standings.json（_fetch_sporttery_standings.py 抓体彩 getTablesV2.qry）
try:
    SPORT_STD = json.load(open('sporttery_standings.json', encoding='utf-8')).get('leagues') or {}
    SPORT_STD_AT = json.load(open('sporttery_standings.json', encoding='utf-8')).get('fetched_at') or ''
except Exception:
    SPORT_STD, SPORT_STD_AT = {}, ''

# 这些赛事虽在 CUP_EXTRA 有手写榜，但体彩官方榜数据更全更新（已人工核对队名/轮次），
# 改用体彩主源；其余 CUP_EXTRA 保留人工核查的手写榜。
SPORT_OVERRIDE_CUP = {'欧国联'}

# ---------- 腾讯体育积分榜（体彩未收录赛事兜底：欧冠等） ----------
# 数据：qq_standings.json（_fetch_qq_standings.py 抓 sports.qq.com 同源接口）
try:
    QQ_STD = json.load(open('qq_standings.json', encoding='utf-8')).get('leagues') or {}
    QQ_STD_AT = json.load(open('qq_standings.json', encoding='utf-8')).get('fetched_at') or ''
except Exception:
    QQ_STD, QQ_STD_AT = {}, ''

# ---------- Fox Sports 积分榜（腾讯也没有的杯赛：解放者杯、欧罗巴） ----------
# 数据：fox_standings.json（_fetch_fox_standings.py 解析 foxsports 积分榜页 SSR 表格）
try:
    FOX_STD = json.load(open('fox_standings.json', encoding='utf-8')).get('leagues') or {}
    FOX_STD_AT = json.load(open('fox_standings.json', encoding='utf-8')).get('fetched_at') or ''
except Exception:
    FOX_STD, FOX_STD_AT = {}, ''

# ---------- UEFA 官方积分榜（Fox 也不覆盖的欧战：欧协联） ----------
# 数据：uefa_standings.json（_fetch_uefa_standings.py 解析 uefa.com 官方积分榜页；
#       本机直连被 CDN 拒时保留原文件，可经 WorkBuddy WebFetch 通道刷新）
try:
    UEFA_STD = json.load(open('uefa_standings.json', encoding='utf-8')).get('leagues') or {}
    UEFA_STD_AT = json.load(open('uefa_standings.json', encoding='utf-8')).get('fetched_at') or ''
except Exception:
    UEFA_STD, UEFA_STD_AT = {}, ''

# 杯赛/联赛的「关键线」：名次 → 含义（只列能确定的，别编）
ZONE_LINES = {
    '欧冠': [(8, '前 8 直接进 16 强'), (24, '附加赛末位')],
    '欧罗巴': [(8, '前 8 直接进 16 强'), (24, '附加赛末位')],
    '欧协联': [(8, '前 8 直接进 16 强'), (24, '附加赛末位')],
}


# 竞彩简称 → 榜单全名（自动匹配兜不住的，逐个补；腾讯/7M 全名都适用）
QQ_TEAM_ALIAS = {
    '东京FC': 'FC东京',
    '莱红牛': 'RB莱比锡',
    '维京': 'Viking',
    '里斯本': '葡萄牙体育',
    'LASK林茨': '林茨',
    '布拉迪斯': '布拉迪斯拉发',
    '萨巴赫': 'Sabah',
    '帕梅拉斯': '帕尔梅拉斯',
    '弗鲁米嫩': '弗鲁米嫩塞',
}


def _qq_team(name, teams):
    """报告队名（竞彩简称）→ 榜单队名（全称）。

    顺序：完全一致 → 别名表 → 双向子串 → 相似度。双向子串是必要的：
    竞彩常写「LASK林茨」而榜上是「林茨」，只判断单向会漏。
    榜名已在 _std_teams 归一为大陆简称，这里把报告名也过同一张表，
    保证「埃因霍温/PSV燕豪芬」这类跨译名也能同名命中。
    """
    import difflib
    from standings_alias import cn
    name = cn(name)
    names = [t['name'] for t in teams if t.get('name')]
    if not name or not names:
        return None
    if name in names:
        return name
    al = QQ_TEAM_ALIAS.get(name)
    if al:
        if al in names:
            return al
        sub = [c for c in names if al in c or c in al]
        if sub:
            return min(sub, key=len)
    sub = [c for c in names if name in c or c in name]
    if sub:
        return min(sub, key=len)
    best, ratio = None, 0.0
    for c in names:
        r = difflib.SequenceMatcher(None, name, c).ratio()
        if r > ratio:
            best, ratio = c, r
    return best if ratio >= 0.55 else None


def _std_teams(teams):
    """7M / 腾讯 / Fox 三种榜 → 统一字段（rank/name/p/w/d/l/gf/ga/gd/pts）。

    Fox 榜为英文原名 + zh 对照表，取值顺序 name_zh → zh → name；
    腾讯榜无进失球，gf/ga/gd 保持 None，渲染时自动省略这几列。
    7M 榜全用港澳台译名 → standings_alias.cn() 归一成大陆常用简称（幂等）。
    """
    from standings_alias import cn, _has_cjk
    out = []
    for t in teams:
        # 7M 行 name 是中文（繁体港译）才是权威；name_zh 是简体港译，优先取它会漏掉常用名。
        # 腾讯/Fox 行 name 是英文原名，中文在 name_zh/zh。
        cand = [t.get('name'), t.get('name_zh'), t.get('zh')]
        tname = ''
        for _x in cand:
            if _x and _has_cjk(_x) and cn(_x) != _x:
                tname = cn(_x)
                break
        if not tname:
            zh = [x for x in cand if x and _has_cjk(x)]
            tname = cn(zh[0]) if zh else (cand[0] or '')
        d = {'rank': int(t.get('rank') or 0),
             'name': tname,
             'p': int(t.get('p') or 0), 'w': int(t.get('w') or 0),
             'd': int(t.get('d') or 0), 'l': int(t.get('l') or 0),
             'pts': int(t.get('pts') or 0)}
        for k in ('gf', 'ga', 'gd'):
            v = t.get(k)
            d[k] = int(v) if isinstance(v, (int, float)) else None
        # 体彩等源只给进/失球、无净胜球字段：有 gf/ga 时补齐 gd，避免整行「—」。
        if d['gd'] is None and d['gf'] is not None and d['ga'] is not None:
            d['gd'] = d['gf'] - d['ga']
        out.append(d)
    return out


# ---------- 逐场卡片用的榜位索引（体彩 → 7M → 腾讯 → Fox → UEFA 依次兜底）----------
_STD_ROWS = {}


def std_rows(league):
    """某赛事的统一积分榜行；分组赛（解放者杯）拍平并带组名。"""
    if league in _STD_ROWS:
        return _STD_ROWS[league]
    rows = []
    # 主源：体彩（全量联赛，大陆简体队名）；分组赛拍平并带组名
    if SPORT_STD.get(league) and (SPORT_STD[league].get('groups') or []):
        for g in SPORT_STD[league]['groups']:
            for t in _std_teams(g.get('teams') or []):
                t['grp'] = g.get('name') or ''
                rows.append(t)
    if rows:
        _STD_ROWS[league] = rows
        return rows
    try:
        _ld = json.load(open('league_data.json', encoding='utf-8')).get('leagues', {})
    except Exception:
        _ld = {}
    parsed = _ld.get(league)
    if parsed and parsed.get('teams'):
        rows = _std_teams(parsed['teams'])
        for t in rows:
            t['grp'] = ''
    elif QQ_STD.get(league) and (QQ_STD[league].get('teams') or []):
        rows = _std_teams(QQ_STD[league]['teams'])
        for t in rows:
            t['grp'] = ''
    elif FOX_STD.get(league):
        for g in (FOX_STD[league].get('groups') or []):
            for t in _std_teams(g.get('teams') or []):
                t['grp'] = g.get('name') or ''
                rows.append(t)
    elif UEFA_STD.get(league):
        for g in (UEFA_STD[league].get('groups') or []):
            for t in _std_teams(g.get('teams') or []):
                t['grp'] = g.get('name') or ''
                rows.append(t)
    _STD_ROWS[league] = rows
    return rows


def std_of(team, league):
    """报告队名（竞彩简称）→ 该赛事榜行（rank/pts/p/w/d/l/gf/ga/grp）。"""
    rows = std_rows(league)
    if not rows or not team:
        return None
    n = _qq_team(team, rows)
    if not n:
        return None
    for t in rows:
        if t['name'] == n:
            return t
    return None


def _rank_range(teams, tname, new_pts):
    """新积分下的名次区间（最好~最差）。

    最好：其余队本轮不再得分，只按当前积分排；
    最差：当前积分落后 3 分以内的队本轮全赢，凭净胜球/总进球压过本队。
    """
    others = [t for t in teams if t['name'] != tname]
    best = sum(1 for t in others if t['pts'] > new_pts) + 1
    worst = sum(1 for t in others if t['pts'] >= new_pts - 3) + 1
    return best, max(best, worst)


def _fmt_rr(b, w):
    return f'第 {b} 名' if b == w else f'第 {b} 名（最差 {w}）'


def _match_played(m):
    """本场是否已有赛果（补跑历史日期时榜单已含结果，不能再做赛前模拟）。"""
    pair = {m['home'], m['away']}
    for side in ('home', 'away'):
        for r in LG_FORM.get((m[side], m.get('league'))) or []:
            if r['date'] == TODAY and {r['home'], r['away']} == pair:
                return f'{r["hg"]}-{r["ag"]}'
    return None


def _is_past_report():
    """报告日期早于今天（补跑历史）→ 榜单已是赛后状态，不能再做赛前模拟。"""
    from datetime import date
    try:
        return date.fromisoformat(str(TODAY)[:10]) < date.today()
    except Exception:
        return False


def _zone_gaps(teams, zones):
    """关键线的名次/积分/含义，供「距线」小签与赛前模拟共用。"""
    out = []
    for pos, meaning in zones or ():
        line = next((t for t in teams if t['rank'] == pos), None)
        if line:
            out.append((pos, line['pts'], meaning))
    return out


def _sit_tail(m, teams, H, A, zones, key_line=True):
    """形势块尾部：关键线（同组只出一次）+ 名次相邻的卡位对手。"""
    o = []
    if key_line:
        segs = [f'第 {pos} 名 {pts} 分（{esc(meaning)}）'
                for pos, pts, meaning in _zone_gaps(teams, zones)]
        if segs:
            o.append('<div class="sit-line">关键线：' + ' ｜ '.join(segs) + '</div>')
    # 卡位对手：名次相邻（±3）的球队，本场结果会直接改写这些队的位置
    near = [t for t in teams if abs(t['rank'] - H['rank']) <= 3
            and t['name'] not in (H['name'], A['name'])]
    if near:
        nm = '、'.join(f'{esc(t["name"])} #{t["rank"]} {t["pts"]}分' for t in near[:3])
        o.append(f'<div class="sit-near">名次相邻：{nm}</div>')
    return '\n'.join(o)


def _zone_line(teams, zones):
    """关键线（欧冠前 8 / 第 24 等）提到「每联赛一次」，不再逐场重复。"""
    segs = []
    for pos, meaning in (zones or ()):
        line = next((t for t in teams if t['rank'] == pos), None)
        if not line:
            continue
        segs.append(f'第 {pos} 名 <b>{line["pts"]}</b> 分 · {esc(line["name"])}'
                    f'（{esc(meaning)}）')
    if not segs:
        return ''
    return f'        <div class="sit-zone">关键线：{" ｜ ".join(segs)}</div>'


def _past_note():
    """历史补跑的统一说明：每个赛事只说一次，不逐场重复。"""
    if not _is_past_report():
        return ''
    return ('        <div class="sit-note">历史日期补跑，榜单为赛后状态，只列榜位与相邻对手。</div>')


def situation_block(m, teams, zones=None, key_line=True):
    """本场三种结果对积分榜的影响：双方名次区间 + 距关键线 + 卡位对手。

    名次区间：「最好」按其余球队本轮不再得分算，「最差」按落后 3 分以内的
    球队本轮全赢算（同分再比净胜球），所以给的是「第 X 名（最差 Y）」而不是单一数字。
    只做榜面直接影响，不臆测后续赛程（数据源不含未来赛程）。
    """
    if not teams:
        return ''
    th, ta = _qq_team(m['home'], teams), _qq_team(m['away'], teams)
    if not (th and ta):
        return ''
    H = next(t for t in teams if t['name'] == th)
    A = next(t for t in teams if t['name'] == ta)
    res = _match_played(m)
    if res or _is_past_report():
        # 历史补跑的统一说明提到每个赛事一次，这里只给比分，不再逐场重复同一句话
        note = f'本场已结束（{esc(res)}），上列为赛后实际名次。' if res else ''
        return ('<div class="sit-block"><div class="sit-row">'
                f'<span class="sit-team">{esc(m["home"])} #{H["rank"]}</span>'
                f'<span class="sit-now">{H["pts"]} 分（{H["p"]} 场）</span>'
                f'<span class="sit-team">{esc(m["away"])} #{A["rank"]}</span>'
                f'<span class="sit-now">{A["pts"]} 分（{A["p"]} 场）</span>'
                + (f'<span class="sit-now">{note}</span>' if note else '')
                + '</div>' + _sit_tail(m, teams, H, A, zones, key_line) + '</div>')
    zg = _zone_gaps(teams, zones)
    o = ['<div class="sit-block">']
    for label, t in ((m['home'], H), (m['away'], A)):
        cards = []
        for lab, add in (('赢', 3), ('平', 1), ('负', 0)):
            np_ = t['pts'] + add
            b, w = _rank_range(teams, t['name'], np_)
            cards.append('<div class="sit-r">'
                         f'<span class="sit-rl">{lab}</span>'
                         f'<span class="sit-rp">{np_} 分</span>'
                         f'<span class="sit-rr">第 {b} 名</span>'
                         + (f'<span class="sit-rw">最差 {w}</span>' if w > b else '')
                         + '</div>')
        gaps = ''
        for pos, pts, _ in zg:
            d = t['pts'] - pts
            cls = 'up' if d >= 0 else 'down'
            gaps += f'<span class="sit-gap {cls}">距{pos} {d:+d}</span>'
        o.append('<div class="sit-side">'
                 '<div class="sit-side-h">'
                 f'<span class="sit-team">{esc(label)}</span>'
                 f'<span class="sit-now">现 #{t["rank"]} · {t["pts"]} 分（{t["p"]} 场）</span>'
                 + gaps + '</div>'
                 '<div class="sit-results">' + ''.join(cards) + '</div>'
                 '</div>')
    o.append(_sit_tail(m, teams, H, A, zones, key_line))
    o.append('</div>')
    return '\n'.join(o)


# 队名对照别名（Fox 英文榜 / 腾讯中文榜 / 7M 全称都可能与竞彩简称不同）
STD_ZONES = {
    '欧冠': [(1, 8, 'z1'), (9, 24, 'z2'), (25, 999, 'z3')],
    '欧罗巴': [(1, 8, 'z1'), (9, 24, 'z2'), (25, 999, 'z3')],
    '欧协联': [(1, 8, 'z1'), (9, 24, 'z2'), (25, 999, 'z3')],
    '解放者杯': [(1, 2, 'z1'), (3, 3, 'z2'), (4, 999, 'z3')],   # 组内名次
}
# 体彩主源下的赛制说明（单组联赛阶段榜 / 多组小组赛榜）
STD_LEAGUE_NOTE = {
    '欧冠': '欧冠联赛阶段 36 队单循环 8 轮：前 8 直接进 16 强，第 9-24 名进附加赛，第 25-36 名直接淘汰。',
    '欧罗巴': '欧罗巴联赛阶段 36 队单循环 8 轮：前 8 直接进 16 强，第 9-24 名进附加赛，第 25-36 名直接淘汰。',
    '欧协联': '欧协联联赛阶段 36 队单循环 6 轮：前 8 直接进 16 强，第 9-24 名进附加赛，第 25-36 名直接淘汰。',
}
STD_GROUP_NOTE = {
    '解放者杯': '解放者杯赛制：32 队分 8 组、每组单循环 6 轮，组内前 2 名晋级 16 强，第 3 名转南美杯，第 4 名出局。',
    '欧国联': '欧洲国家联赛共 54 队分 A/B/C/D 四级，A/B/C 级各 4 组、D 级 2 组，组内主客双循环；A 级各组前两名进 8 强淘汰赛，B/C 级各组头名升级。',
}
STD_LEGEND = {
    '欧冠': '绿＝前 8 直接进 16 强 ｜ 橙＝9-24 打附加赛 ｜ 灰＝25-36 淘汰',
    '欧罗巴': '绿＝前 8 直接进 16 强 ｜ 橙＝9-24 打附加赛 ｜ 灰＝25-36 淘汰',
    '欧协联': '绿＝前 8 直接进 16 强 ｜ 橙＝9-24 打附加赛 ｜ 灰＝25-36 淘汰',
    '解放者杯': '绿＝组内前 2 晋级 16 强 ｜ 橙＝第 3 转南美杯 ｜ 灰＝小组出局',
}


def _zone_cls(rank, zones):
    for lo, hi, cls in zones or ():
        if lo <= rank <= hi:
            return cls
    return ''


def std_table(teams, hi=(), zones=None, has_goals=True, indent='      '):
    """完整积分榜表格（左栏主表）：名次 / 球队 / 赛 / 胜平负 / [进失净] / 积分。

    全部数值直读，不做压缩；分区着色照 zones，本日参赛队整行 .hi 高亮。
    has_goals=False（腾讯榜无进失球）时自动少那三列，不摆一堆「—」。
    """
    head = '<th>#</th><th class="cell-left">球队</th><th>赛</th><th>胜</th><th>平</th><th>负</th>'
    if has_goals:
        head += '<th>进</th><th>失</th><th>净</th>'
    head += '<th>分</th>'
    o = [f'{indent}<table class="league-tbl standings std-main">',
         f'{indent}  <tr>{head}</tr>']
    for t in teams:
        cls = ' '.join(x for x in (_zone_cls(t['rank'], zones),
                                   'hi' if t['name'] in hi else '') if x)
        cells = (f'<td>{t["rank"]}</td><td class="cell-left">{esc(t["name"])}</td>'
                 f'<td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td><td>{t["l"]}</td>')
        if has_goals:
            gd = t.get('gd')
            if isinstance(gd, int):
                gdt = '0' if gd == 0 else f'{gd:+d}'
                cells += (f'<td>{t.get("gf", "—")}</td><td>{t.get("ga", "—")}</td>'
                          f'<td>{gdt}</td>')
            else:
                cells += '<td>—</td><td>—</td><td>—</td>'
        cells += f'<td class="pts">{t["pts"]}</td>'
        o.append(f'{indent}  <tr class="{cls}">{cells}</tr>')
    o.append(f'{indent}</table>')
    return o


def _split_card(lg, sub, src, at, left, right):
    """赛事卡片骨架：标题 + 来源行 + 左右两栏（左=积分榜，右=形势分析）。"""
    o = [f'    <h4>{esc(lg)} <span class="h4-sub">· {esc(sub)}</span></h4>',
         f'    <div class="league-src">数据更新：{esc(at)} ｜ {esc(src)}</div>',
         '    <div class="lg-split">',
         '      <div class="lg-col">',
         '        <div class="col-h">积分榜</div>']
    o.extend(left)
    o.extend(['      </div>',
              '      <div class="lg-col">',
              '        <div class="col-h">形势分析</div>'])
    o.extend(right)
    o.extend(['      </div>', '    </div>'])
    return o


def std_full(teams, has_goals=True, summary='查看完整积分榜'):
    """完整积分榜（折叠）。2026-10-22 起主榜已常驻展开，此函数仅供需要折叠的场景复用。"""
    o = [f'    <details class="std-full"><summary>{esc(summary)}</summary>']
    o.extend(std_table(teams, (), None, has_goals, indent='      '))
    o.append('    </details>')
    return o


def _std_hi(ms, teams):
    """本日参赛队 → 榜内规范名集合（用于高亮）。"""
    hi = set()
    for m in ms:
        for side in ('home', 'away'):
            n = _qq_team(m[side], teams)
            if n:
                hi.add(n)
    return hi


def _legend_line(lg, hi, extra=''):
    txt = STD_LEGEND.get(lg, '')
    parts = [p for p in (txt, '高亮＝本日参赛队', extra) if p]
    return f'    <div class="std-legend">{" ｜ ".join(parts)}</div>'


def std_league_card(lg, ms, teams, src, at, zones=None, note='', has_goals=True):
    """单张榜（欧冠/欧罗巴/各国联赛）：左栏完整积分榜表格，右栏本日对阵形势。"""
    hi = _std_hi(ms, teams)
    left = ['        <div class="std-scroll">']
    left.extend(std_table(teams, hi, zones, has_goals, indent='          '))
    left.append('        </div>')
    left.append(_legend_line(lg, hi))
    right = []
    pn = _past_note()
    if pn:
        right.append(pn)
    zl = _zone_line(teams, ZONE_LINES.get(lg))
    if zl:
        right.append(zl)
    right.append('        <div class="league-impact">')
    for m in ms:
        right.append(f'          <div class="impact-row">'
                     f'<span class="tag tag-blue">{esc(m["matchNumStr"])}</span> '
                     f'{esc(m["home"])} vs {esc(m["away"])}</div>')
        right.append(situation_block(m, teams))
    right.append('        </div>')
    if note:
        right.append(f'        <p class="league-note">{note}</p>')
    return _split_card(lg, '积分榜', src, at, left, right)


def _grp_name(raw):
    """小组名规范化：体彩英文组名翻成中文，已含「组」或已是中文描述则不重复拼。"""
    import re
    s = (raw or '').strip()
    if not s:
        return '小组'
    m = re.match(r'^League\s+([A-Za-z0-9]+)\s+Group\s+(\d+)\s*$', s, re.I)
    if m:
        return f'{m.group(1).upper()} 级 · 第 {m.group(2)} 组'
    m = re.match(r'^Group\s+([A-Za-z0-9]+)\s*$', s, re.I)
    if m:
        return f'{m.group(1).upper()} 组'
    if re.match(r'^[A-Za-z0-9]{1,3}$', s):
        return f'{s.upper()} 组'
    if '组' in s or re.search(r'[\u4e00-\u9fff]', s):
        return s
    return f'{s} 组'


def std_group_card(lg, ms, groups, src, at, note=''):
    """分组赛榜（解放者杯等）：左栏展开本日参赛队所在小组的完整表格，其余小组折叠。

    小组赛已收官时不再做「赢/平/负→名次」模拟（积分不会再变），
    改为给两队的出线结论；仍未收官则按组内名次照常模拟。
    groups 需为 [{'name': 'A', 'teams': [...已 _std_teams 归一...]}]。
    """
    allt = [t for g in groups for t in g['teams']]
    hi = set()
    for m in ms:
        for side in ('home', 'away'):
            n = _qq_team(m[side], allt)
            if n:
                hi.add(n)
    shown = [g for g in groups if any(t['name'] in hi for t in g['teams'])] or groups[:1]
    rest = [g for g in groups if g not in shown]
    done = len({t['p'] for t in allt}) == 1 and allt[0]['p'] >= 3   # 场次齐平且踢过 → 小组赛收官

    left = ['        <div class="std-grp">']
    for g in shown:
        left.append('          <div class="std-grp-block">')
        left.append(f'            <div class="gname">{esc(_grp_name(g["name"]))}</div>')
        left.extend(std_table(g['teams'], hi, STD_ZONES.get(lg), True, indent='            '))
        left.append('          </div>')
    left.append('        </div>')
    left.append(_legend_line(lg, hi))
    if rest:
        left.append(f'        <details class="std-full"><summary>其余 {len(rest)} 个小组'
                    f'（{"、".join(_grp_name(g["name"]) for g in rest)}）</summary>')
        for g in rest:
            left.append('          <div class="std-grp-block">')
            left.append(f'            <div class="gname">{esc(_grp_name(g["name"]))}</div>')
            left.extend(std_table(g['teams'], (), STD_ZONES.get(lg), True, indent='            '))
            left.append('          </div>')
        left.append('        </details>')

    right = ['        <div class="league-impact">']
    last_g = None
    for m in ms:
        right.append(f'          <div class="impact-row">'
                     f'<span class="tag tag-blue">{esc(m["matchNumStr"])}</span> '
                     f'{esc(m["home"])} vs {esc(m["away"])}</div>')
        if done:
            right.append(_sit_group_done(m, groups, allt))
        else:
            g = next((g for g in groups if _qq_team(m['home'], g['teams'])), groups[0])
            right.append(situation_block(m, g['teams'],
                                         [(2, '组内前 2 晋级'), (3, '第 3 转南美杯')],
                                         key_line=(g is not last_g)))
            last_g = g
    right.append('        </div>')
    if note:
        right.append(f'        <p class="league-note">{note}</p>')
    return _split_card(lg, '小组积分榜', src, at, left, right)


def _sit_group_done(m, groups, allt):
    """小组赛收官后的静态说明：两队在各自小组的名次与出线结论。"""
    o = ['<div class="sit-block">']
    for side in ('home', 'away'):
        nm = m[side]
        canon = _qq_team(nm, allt)
        t = next((x for x in allt if x['name'] == canon), None)
        g = next((g for g in groups if any(x['name'] == canon for x in g['teams'])), None)
        if not (g and t):
            o.append(f'<div class="sit-row"><span class="sit-team">{esc(nm)}</span>'
                     f'<span class="sit-now">榜内未匹配到该队</span></div>')
            continue
        verdict = '出线' if t['rank'] <= 2 else ('转南美杯' if t['rank'] == 3 else '小组出局')
        o.append(f'<div class="sit-row"><span class="sit-team">{esc(nm)}</span>'
                 f'<span class="sit-now">{esc(g["name"])} 组第 {t["rank"]} · {t["pts"]} 分'
                 f'（{t["p"]} 场 {t["w"]}胜{t["d"]}平{t["l"]}负）→ <b>{verdict}</b></span></div>')
    o.append('<div class="sit-line">小组赛已收官（各组均踢满 6 轮），榜单为最终成绩，'
             '本场淘汰赛不再产生小组积分变动；淘汰赛阶段无积分榜，晋级只看两回合比分。</div>')
    o.append('</div>')
    return '\n'.join(o)


def build_league_sec(matches):
    """五、当日赛事联赛形势：用 7M 真实积分榜，每联赛单独一张卡。
    含：当前积分榜（排名/赛/胜平负/进失/净/分，欧冠·欧联·降级区着色）
        + 本日对阵积分影响（双方当前排名与积分，及本场胜负对积分的摆动）。
    未来赛程：7M 数据库不含，本节日聚焦「当前排名 + 本日对阵影响」；
    7M 未收录的联赛（美职联 MLS、韩职 K 联赛等）改用联网核查的权威积分榜补充。"""
    import _league_match as LM
    from collections import OrderedDict
    league_data = {}
    try:
        league_data = json.load(open('league_data.json', encoding='utf-8')).get('leagues', {})
    except Exception:
        league_data = {}
    idx = LM.build_index(league_data)
    grouped = OrderedDict()
    for m in matches:
        grouped.setdefault(m.get('league') or '未知', []).append(m)
    out = ['<h2>五、当日赛事联赛与杯赛形势</h2>',
           '<div class="league-overview-grid">']
    for lg, ms in grouped.items():
        out.append('  <div class="league-card">')
        parsed = league_data.get(lg)
        # 主源：中国体育彩票积分榜（2026-11-16 起）。覆盖全量联赛、大陆简体队名。
        # 单组榜 → std_league_card；分组赛 → std_group_card；杯赛特例 CUP_EXTRA 仍走原逻辑，
        # 例外：SPORT_OVERRIDE_CUP 列出的赛事（人工核查过体彩数据更全更新）改用体彩榜。
        if SPORT_STD.get(lg) and (lg not in CUP_EXTRA or lg in SPORT_OVERRIDE_CUP):
            _cfg = SPORT_STD[lg]
            _gs = [{'name': g.get('name') or '', 'teams': _std_teams(g.get('teams') or [])}
                   for g in (_cfg.get('groups') or []) if g.get('teams')]
            _sat = SPORT_STD_AT[:16].replace('T', ' ')
            if _gs:
                if len(_gs) > 1:
                    out.extend(std_group_card(
                        lg, ms, _gs, '来源 中国体育彩票（sporttery.cn）', _sat,
                        note=STD_GROUP_NOTE.get(lg, '')))
                else:
                    out.extend(std_league_card(
                        lg, ms, _gs[0]['teams'], '来源 中国体育彩票（sporttery.cn）',
                        _sat, STD_ZONES.get(lg), STD_LEAGUE_NOTE.get(lg, '')))
                out.append('  </div>')
                continue
        # 腾讯榜补充：体彩/7M 未收录的赛事（欧冠等）用真实榜单，而不是写「无数据源」
        if not (parsed and parsed.get('teams')) and QQ_STD.get(lg) and lg not in CUP_EXTRA:
            _t = _std_teams(QQ_STD[lg].get('teams') or [])
            nq = ''
            if lg == '欧冠':
                nq = ('欧冠联赛阶段 36 队单循环 8 轮：前 8 直接进 16 强，第 9-24 名进附加赛，'
                      '第 25-36 名直接淘汰。')
            out.extend(std_league_card(
                lg, ms, _t, '来源 腾讯体育（sports.qq.com）',
                QQ_STD_AT[:16].replace('T', ' '), STD_ZONES.get(lg), nq, has_goals=False))
            out.append('  </div>')
            continue
        # Fox 榜补充：腾讯也没有的杯赛（解放者杯分组赛、欧罗巴联赛阶段）
        if not (parsed and parsed.get('teams')) and FOX_STD.get(lg) and lg not in CUP_EXTRA:
            cfg = FOX_STD[lg]
            _gs = [{'name': g.get('name') or '', 'teams': _std_teams(g.get('teams') or [])}
                   for g in (cfg.get('groups') or []) if g.get('teams')]
            _at = FOX_STD_AT[:16].replace('T', ' ')
            if not _gs:
                pass
            elif cfg.get('type') == 'group' and len(_gs) > 1:
                out.extend(std_group_card(
                    lg, ms, _gs, '来源 Fox Sports（foxsports.com）', _at,
                    note='解放者杯赛制：32 队分 8 组、每组单循环 6 轮，组内前 2 名晋级 16 强，'
                         '第 3 名转南美杯，第 4 名出局。'))
                out.append('  </div>')
                continue
            else:
                nq = ('欧罗巴联赛阶段 36 队单循环 8 轮：前 8 直接进 16 强，第 9-24 名进附加赛，'
                      '第 25-36 名直接淘汰。')
                out.extend(std_league_card(
                    lg, ms, _gs[0]['teams'], '来源 Fox Sports（foxsports.com）',
                    _at, STD_ZONES.get(lg), nq))
                out.append('  </div>')
                continue
        # UEFA 官方榜补充：Fox 也不覆盖的欧战（欧协联联赛阶段）
        if not (parsed and parsed.get('teams')) and UEFA_STD.get(lg) and lg not in CUP_EXTRA:
            cfg = UEFA_STD[lg]
            _gs = [{'name': g.get('name') or '', 'teams': _std_teams(g.get('teams') or [])}
                   for g in (cfg.get('groups') or []) if g.get('teams')]
            _at = UEFA_STD_AT[:16].replace('T', ' ')
            if _gs:
                nq = ('欧协联联赛阶段 36 队单循环 6 轮：前 8 直接进 16 强，'
                      '第 9-24 名进附加赛，第 25-36 名直接淘汰。')
                out.extend(std_league_card(
                    lg, ms, _gs[0]['teams'], '来源 UEFA 官方（uefa.com）',
                    _at, STD_ZONES.get(lg), nq))
                out.append('  </div>')
                continue
        # 美职：数据源缺失，直接说明
        if lg in LM.UNAVAILABLE:
            out.append(f'    <h4>{esc(lg)}</h4>')
            out.append(f'    <p class="league-note">{esc(LM.UNAVAILABLE[lg])}。本节其余联赛展示真实积分榜。</p>')
            out.append('  </div>')
            continue
        if lg in CUP_EXTRA:
            out.extend(cup_card(lg, ms))
            out.append('  </div>')
            continue
        if not parsed or not parsed.get('teams'):
            out.append(f'    <h4>{esc(lg)}</h4>')
            out.append('    <p class="league-note">体彩、7M、腾讯体育、Fox Sports、UEFA 官方五个来源都未收录该赛事积分榜，'
                       '本节跳过排名与形势分析。</p>')
            out.append('  </div>')
            continue
        season = parsed.get('season_zh') or parsed.get('season', '')
        updated = parsed.get('summary', {}).get('last_update', '')
        _std = _std_teams(parsed['teams'])
        # 积分榜：完整表格（左栏），分区按 7M 的 note 着色
        zmap, has_cup, has_rel = {}, False, False
        for t, s in zip(parsed['teams'], _std):
            note = t.get('note_zh') or t.get('note', '') or ''
            if '盃' in note or '杯' in note:
                zmap[s['rank']] = 'z1'
                has_cup = True
            elif '降' in note:
                zmap[s['rank']] = 'z3'
                has_rel = True
        left = ['        <div class="std-scroll">']
        left.extend(std_table(_std, _std_hi(ms, _std),
                              [(r, r, c) for r, c in zmap.items()], True, indent='          '))
        left.append('        </div>')
        leg = []
        if has_cup:
            leg.append('绿＝杯赛/欧战区')
        if has_rel:
            leg.append('灰＝降级区')
        left.append(f'        <div class="std-legend">'
                    f'{" ｜ ".join(leg + ["高亮＝本日参赛队"])}</div>')
        # 本日对阵 · 积分影响（右栏）
        right = []
        pn = _past_note()
        if pn:
            right.append(pn)
        zl = _zone_line(_std, ZONE_LINES.get(lg))
        if zl:
            right.append(zl)
        right.append('        <div class="league-impact">')
        for m in ms:
            h = LM.match_team(m['home'], lg, idx)
            a = LM.match_team(m['away'], lg, idx)
            swing = ''
            if h and a:
                gap = h['pts'] - a['pts']
                swing = f'（分差 {gap:+d}'
                swing += ' · 卡位对话）' if h['rank'] != a['rank'] and abs(gap) <= 3 else '）'
            right.append(
                f'          <div class="impact-row"><span class="tag tag-blue">{esc(m["matchNumStr"])}</span> '
                f'{esc(m["home"])} vs {esc(m["away"])}{esc(swing)}</div>')
            right.append(situation_block(m, _std))
        right.append('        </div>')
        # 模型看点（一句话，公开页安全）
        _note = league_note(ms)
        if _note:
            right.append(f'        <p class="league-note">{_note}</p>')
        out.extend(_split_card(lg, season or '积分榜', '来源 7M 体育数据库', updated, left, right))
        out.append('  </div>')
    out.append('</div>')
    return '\n'.join(out)


# ── 杯赛附加数据（英锦标赛 2026-27 小组赛）──────────────────────────────
# 来源：7M 体育数据库 / BBC Sport / ESPN（小组表）、新浪体育（赛制）
CUP_EXTRA = {
    '英锦标赛': {
        'title': "英锦标赛（Jersey Mike's Trophy）2026-27",
        'src': '小组数据来源：7M 体育数据库 / BBC Sport / ESPN ｜ 赛制来源：新浪体育',
        'rules': [
            '参赛 64 队：英甲 24 队 + 英乙 24 队 + 16 支英超一级学院(U21)队；分南北两区、每区 8 组、每组 4 队。',
            '小组赛单循环（每队 3 场），每组前 2 名晋级 32 强淘汰赛；小组第一为种子，32 强主场对阵他组第二。',
            '计分：胜 3 分、平 1 分、负 0 分；小组赛战平直接点球决胜，点球取胜方额外得 1 分（平局双方共得 2 分）。',
            '淘汰赛自 32 强起单场决胜，90 分钟战平直接点球；决赛 2027-04-11 于温布利球场举行。',
        ],
        'groups': [
            {'name': '北部 B 组', 'teams': [
                ('维冈竞技', 1, 1, 0, 0, 3, 2, 3),
                ('布莱克浦', 0, 0, 0, 0, 0, 0, 0),
                ('克鲁', 0, 0, 0, 0, 0, 0, 0),
                ('阿斯顿维拉 U21', 1, 0, 0, 1, 2, 3, 0)],
             'note': '维冈竞技已完成小组首战（3-2 胜阿斯顿维拉 U21），本场为布莱克浦的小组首秀；克鲁与阿斯顿维拉 U21 同轮相遇。'},
            {'name': '北部 F 组', 'teams': [
                ('格林斯比', 0, 0, 0, 0, 0, 0, 0),
                ('诺茨郡', 0, 0, 0, 0, 0, 0, 0),
                ('伯顿艾尔宾', 0, 0, 0, 0, 0, 0, 0),
                ('诺丁汉森林 U21', 0, 0, 0, 0, 0, 0, 0)],
             'note': '本组尚无球队出场，本轮两场同时开打：诺茨郡 vs 格林斯比、伯顿艾尔宾 vs 诺丁汉森林 U21。'},
            {'name': '南部 H 组', 'teams': [
                ('布伦特福德 U21', 0, 0, 0, 0, 0, 0, 0),
                ('布罗姆利', 0, 0, 0, 0, 0, 0, 0),
                ('克劳利镇', 0, 0, 0, 0, 0, 0, 0),
                ('米尔顿凯恩斯', 0, 0, 0, 0, 0, 0, 0)],
             'note': '本组尚无球队出场，本轮两场同时开打：米尔顿凯恩斯 vs 克劳利镇、布罗姆利 vs 布伦特福德 U21。'},
        ],
        'league_ctx': [
            '米尔顿凯恩斯：英甲第 22 位（7 战 0 胜 6 平 1 负，8:10，6 分），仍在降级区边缘，英甲仅有的两支未赢球球队之一。',
            '维冈竞技：英甲第 24 位（7 战 1 胜 1 平 5 负，5:12，4 分），积分榜垫底。',
            '克劳利镇：英乙积分榜末位（7 轮 4 分），联赛三连败，防守端 7 轮丢 13 球。',
            '诺茨郡：英甲下游（近 10 场各项赛事仅 1 胜）；格林斯比：英乙中上游（近 10 场 4 胜 4 平 2 负）。',
        ],
        'next': [
            ('2026-10-07', '布莱克浦 vs 克鲁', '北部 B 组'),
            ('2026-10-07', '米尔顿凯恩斯 vs 布伦特福德 U21', '南部 H 组'),
            ('2026-10-07', '伯顿艾尔宾 vs 格林斯比', '北部 F 组'),
        ],
    },
    '亚运男足': {
        'title': '2026 爱知名古屋亚运会男足 · 1/4 决赛',
        'src': '小组积分与赛制来源：出奇体育 ｜ 淘汰赛程来源：亚奥理事会公开赛程 ｜ 赔率：网易彩票',
        'rules': [
            '参赛 15 队（伊拉克抽签前退出）：A/B/C 组各 4 队、D 组 3 队；小组前两名晋级 8 强淘汰赛。',
            '年龄限制：参赛球员原则上须为 2003-01-01 及以后出生，每队最多报名 3 名超龄球员。',
            '淘汰赛 90 分钟战平进入上下半场各 15 分钟加时，仍平则点球决胜。',
            '小组赛已于前三轮结束，本日（09-26）为 1/4 决赛日：A1 日本 U23 vs B2 朝鲜 U23、B1 中国 U23 vs A2 泰国 U23。',
        ],
        'groups': [
            {'name': 'A 组', 'teams': [
                ('日本 U23', 3, 3, 0, 0, 12, 0, 9),
                ('泰国 U23', 3, 2, 0, 1, 8, 6, 6),
                ('吉尔吉斯斯坦 U23', 3, 1, 0, 2, 6, 10, 3),
                ('中国香港 U23', 3, 0, 0, 3, 1, 11, 0)],
             'note': '日本 U23 三战全胜且零失球（12:0）居首，泰国 U23 以小组第二出线，两队分列本日两场 1/4 决赛对阵。'},
            {'name': 'B 组', 'teams': [
                ('中国 U23', 3, 1, 2, 0, 2, 1, 5),
                ('朝鲜 U23', 3, 1, 1, 1, 5, 3, 4),
                ('伊朗 U23', 3, 1, 1, 1, 4, 5, 4),
                ('阿联酋 U23', 3, 0, 2, 1, 1, 3, 2)],
             'note': '中国 U23 以 1 胜 2 平、仅失 1 球拿下 B 组第一（失球为小组最低）；朝鲜 U23 净胜球优势压过伊朗，列小组第二晋级。'},
            {'name': 'C 组', 'teams': [
                ('乌兹别克斯坦 U23', 3, 3, 0, 0, 9, 1, 9),
                ('越南 U23', 3, 1, 1, 1, 3, 3, 4),
                ('菲律宾 U23', 3, 1, 0, 2, 3, 8, 3),
                ('科威特 U23', 3, 0, 1, 2, 2, 5, 1)],
             'note': '乌兹别克斯坦 U23 三战全胜（9:1）列 C 组第一，越南 U23 以小组第二出线。'},
            {'name': 'D 组', 'teams': [
                ('韩国 U23', 2, 2, 0, 0, 6, 1, 6),
                ('沙特阿拉伯 U23', 2, 1, 0, 1, 2, 2, 3),
                ('卡塔尔 U23', 2, 0, 0, 2, 1, 6, 0)],
             'note': 'D 组 3 队单循环、每队 2 场：韩国 U23 全胜居首，沙特阿拉伯 U23 次席，卡塔尔 U23 两连败出局。'},
        ],
        'impact_title': '本日对阵 · 晋级形势',
        'impact_note': '1/4 决赛为单场淘汰制：90 分钟战平进入加时、再平点球决胜，胜者晋级半决赛，负者直接出局（不涉及小组积分）。',
        'ctx_title': '参赛队处境与小组赛表现',
        'league_ctx': [
            '中国 U23（B 组第一）：小组赛 1 胜 2 平仅失 1 球，防守端为 B 组最稳；进攻端 3 场仅入 2 球，攻坚效率是隐患；1/4 决赛对阵 A 组第二泰国 U23。',
            '日本 U23（A 组第一）：小组赛 3 战全胜、12 球 0 失球，为赛事进攻与防守双料第一，1/4 决赛对阵 B 组第二朝鲜 U23。',
            '泰国 U23（A 组第二）：小组赛 2 胜 1 负，8 进 6 失，进攻火力仅次日本。',
            '朝鲜 U23（B 组第二）：小组赛 1 胜 1 平 1 负，5 进 3 失，与伊朗 U23 同分凭净胜球出线。',
            '其余两场 1/4 决赛：C1 乌兹别克斯坦 U23 vs D2 沙特阿拉伯 U23、D1 韩国 U23 vs C2 越南 U23。',
        ],
        'next_title': '后续赛程（淘汰赛）',
        'next': [
            ('2026-09-26', '中国 U23 vs 泰国 U23', '1/4 决赛（本日）'),
            ('2026-09-26', '日本 U23 vs 朝鲜 U23', '1/4 决赛（本日）'),
            ('待官方公布', '半决赛（1/4 决赛胜者对阵）', '亚奥理事会赛程'),
            ('待官方公布', '三四名决赛 / 决赛', '亚奥理事会赛程'),
        ],
        'next_note': '本届亚运会男足淘汰赛后续日期以亚奥理事会（OCA）官方公布为准；2 场 1/4 决赛胜者进入半决赛。',
    },
    '韩职': {
        'title': 'K 联赛 1 2026 · 第 31 轮',
        'src': '积分榜来源：WhenIsTheMatch（API-Football 数据，更新至 2026-09-24）/ SoccerStatsHub ｜ 赛程与赔率：网易彩票 ｜ 赛制：韩国职业足球联盟',
        'rules': [
            '12 队三循环共 33 轮常规赛；常规赛结束后前 6 名进入争冠组（Final A）、后 6 名进入保级组（Final B），各再打 5 轮。',
            '冠军与亚冠精英联赛资格由 Final A 最终排名决定；Final B 末位直接降级，倒数第二参加升降级附加赛。',
            '本日 周日001 江原FC（第 5，29 战 42 分）主场对阵仁川联（第 9，29 战 38 分），为争冠组席位的直接卡位战。',
        ],
        'groups': [
            {'name': 'K 联赛 1 积分榜（截至 2026-09-24）', 'teams': [
                ('FC首尔', 30, 19, 5, 6, 56, 25, 62),
                ('蔚山现代', 30, 14, 5, 11, 45, 40, 47),
                ('济州联', 30, 12, 10, 8, 35, 29, 46),
                ('全北现代', 30, 11, 11, 8, 38, 28, 44),
                ('江原FC', 29, 10, 12, 7, 36, 28, 42),
                ('大田韩亚市民', 30, 10, 10, 10, 46, 37, 40),
                ('浦项制铁', 30, 11, 7, 12, 28, 34, 40),
                ('FC安养', 30, 9, 11, 10, 38, 47, 38),
                ('仁川联', 29, 10, 8, 11, 36, 33, 38),
                ('金泉尚武', 30, 5, 18, 7, 30, 36, 33),
                ('富川1995', 30, 7, 11, 12, 31, 40, 32),
                ('光州FC', 30, 1, 12, 17, 21, 63, 15)],
             'note': 'FC首尔以 62 分领跑（领先次席 15 分）；第 5 至第 9 名（江原 42、大田 40、浦项 40、安养 38、仁川 38）仅差 4 分，争冠组席位争夺集中在 5-8 位之间；光州FC 15 分基本锁定降级区。'},
        ],
        'impact_title': '本日对阵 · 积分影响',
        'impact_note': '江原FC 42 分列第 5、仁川联 38 分列第 9，分差 4 分：江原取胜可稳住争冠组席位；仁川取胜则把差距缩小到 1 分并直接逼近前 6，是本轮最关键的卡位战。',
        'ctx_title': '本日两队处境',
        'league_ctx': [
            '江原FC（第 5，42 分）：本季 29 战 10 胜 12 平 7 负，平局率高达 41%，主场 6 胜 3 平 4 负；争冠组席位仍不稳固，剩余赛程需稳住主场拿分。',
            '仁川联（第 9，38 分）：本季 29 战 10 胜 8 平 11 负，客场 5 胜 4 平 4 负，防守端失球 33 个少于江原；若本场取胜将把分差缩小至 1 分，重燃争冠组希望。',
            '两队同处争冠组与保级组的分水岭区间，本场胜负对第二阶段分组归属影响直接。',
        ],
        'next_title': '后续赛程',
        'next': [
            ('待官方公布', 'K 联赛 1 第 32 轮', '常规赛'),
            ('待官方公布', 'K 联赛 1 第 33 轮（常规赛收官）', '常规赛'),
            ('待官方公布', 'Final A / Final B 分组赛（前 6 / 后 6 各 5 轮）', '争冠组 / 保级组'),
        ],
        'next_note': 'K 联赛 1 常规赛剩余轮次与分组赛日期以韩国职业足球联盟（K League）官方赛程为准。',
    },
    '美职': {
        'title': 'MLS 2026 美职联 · 东区',
        'src': '积分榜来源：FOX Sports（MLS Standings，2026-09-27 更新）｜ 赛程与赔率：网易彩票 ｜ 赛制：MLS 官方',
        'rules': [
            'MLS 分东、西两个分区（东区 15 队、西区 14 队），常规赛每队 34 场；积分不计加时，胜 3 分、平 1 分。',
            '季后赛名额按分区排名分配：东、西区各前 9 名进入季后赛，其中分区第 8、9 名需先进行单场外卡赛。',
            '全联盟常规赛积分最高者获得支持者盾（Supporters\u2019 Shield）；东区第 3 的迈阿密国际已处于季后赛上半区，东区第 14 的哥伦布机员须在剩余赛程大幅追分。',
        ],
        'groups': [
            {'name': 'MLS 东区积分榜（截至 2026-09-27）', 'teams': [
                ('纳什维尔SC', 27, 18, 6, 3, 55, 21, 60),
                ('新英格兰革命', 27, 14, 5, 8, 45, 33, 47),
                ('迈阿密国际', 26, 12, 10, 4, 63, 48, 46),
                ('夏洛特FC', 27, 12, 7, 8, 47, 38, 43),
                ('芝加哥火焰', 26, 12, 6, 8, 46, 38, 42),
                ('费城联合', 27, 11, 6, 10, 54, 44, 39),
                ('奥兰多城', 27, 10, 4, 13, 48, 64, 34),
                ('纽约红牛', 26, 9, 6, 11, 34, 48, 33),
                ('纽约城', 27, 8, 9, 10, 41, 36, 33),
                ('辛辛那提FC', 26, 8, 9, 9, 55, 64, 33),
                ('华盛顿联', 25, 6, 11, 8, 31, 39, 29),
                ('多伦多FC', 27, 6, 11, 10, 39, 51, 29),
                ('亚特兰大联', 27, 7, 6, 14, 32, 45, 27),
                ('哥伦布机员', 26, 7, 5, 14, 37, 42, 26),
                ('蒙特利尔', 27, 6, 6, 15, 34, 54, 24)],
             'note': '纳什维尔SC 以 60 分领跑东区；迈阿密国际 46 分列第 3（进攻端 63 球为东区最高，但 48 个失球偏多）；哥伦布机员 26 分列第 14，与东区第 9 名（33 分）相差 7 分，剩余赛程需连续拿分才能重返季后赛区。'},
        ],
        'impact_title': '本日对阵 · 积分影响',
        'impact_note': '迈阿密国际（第 3，46 分）客场取胜可巩固季后赛上半区与首轮主场优势；哥伦布机员（第 14，26 分）主场取胜才能把与季后赛区的差距缩小到 4 分。',
        'ctx_title': '本日两队处境',
        'league_ctx': [
            '迈阿密国际（东区第 3，46 分，26 战 12 胜 10 平 4 负）：进攻端 63 球为东区最高，但防守端 48 个失球在季后赛球队中偏多，近期连续高比分（6-4、5-3）说明攻强守弱特征明显。',
            '哥伦布机员（东区第 14，26 分，26 战 7 胜 5 平 14 负）：主场 5 胜 2 平 6 负明显好于客场（2 胜 3 平 8 负），剩余赛程抢分压力大。',
            '本季上次交手（2026-08-01）双方 2-2 战平，哥伦布主场对迈阿密近年并非完全处于下风。',
        ],
        'next_title': '后续赛程',
        'next': [
            ('待官方公布', 'MLS 常规赛剩余轮次', '东区'),
            ('待官方公布', 'MLS 季后赛外卡赛（东/西区第 8 vs 第 9）', '季后赛'),
            ('待官方公布', 'MLS 季后赛分区半决赛 / 决赛', '季后赛'),
        ],
        'next_note': 'MLS 常规赛收官与季后赛具体日期以 MLS 官方公布为准。',
    },
    '亚运女足': {
        'title': '2026 爱知·名古屋亚运会女足 · 半决赛',
        'src': '赛程与赔率：网易彩票 ｜ 晋级历程与球队近况：新浪体育 / 腾讯新闻 / 网易体育公开报道 ｜ 赛制：亚奥理事会（OCA）',
        'rules': [
            '亚运会女足共 12 队参赛，先进行小组单循环，随后进入 8 强单场淘汰制（1/4 决赛 → 半决赛 → 决赛）。',
            '淘汰赛为单场决胜：90 分钟战平进入加时赛，加时仍平则以点球决胜；胜者晋级、负者进入三四名决赛。',
            '本日为女足半决赛日：上半区日本女足 vs 韩国女足（静冈体育场 Ecopa），下半区朝鲜女足 vs 中国女足；两场胜者进入 10 月 2 日冠亚军决赛。',
            '本届女足赛事 9 月 14 日揭幕，冠亚军决赛与三四名决赛安排于 2026 年 10 月 2 日（爱知·名古屋亚运会女足决赛日）。',
        ],
        'groups': [],
        'impact_title': '本日对阵 · 晋级形势',
        'impact_note': '半决赛为单场淘汰、无积分计算：胜者晋级 10 月 2 日冠亚军决赛，负者转入三四名决赛；90 分钟战平将进入加时与点球。',
        'ctx_title': '四强晋级历程与关键看点',
        'league_ctx': [
            '朝鲜女足（FIFA 第 11）：本届 4 战轰入 24 球仅失 2 球，小组赛 10-0 孟加拉国、8-0 缅甸，1/4 决赛 5-1 中国台北；阵中 8 名球员来自女足亚冠冠军「我故乡女足」，高位逼抢加快速反击、得分点分散，主帅李裕一称球队「下半场更强、体系成熟」。',
            '中国女足（FIFA 第 16）：1/4 决赛对越南 30 次射门、11 次射正、17 个角球，直到王霜第 109 分钟破门才以 1-0 加时过关，进攻转化率是最大短板，且比对手多打 30 分钟消耗更大；伤停名单：陈晨（赛前伤未随队）、张琳艳（小组赛受伤）、李晴潼（1/4 决赛前热身受伤）、王爱芳（比赛中伤退）、王妍雯（累计黄牌停赛），邵子钦从葡萄牙归队补充锋线。',
            '中朝交锋：两队最近一次正式交锋为 2026 年 3 月女足亚洲杯小组赛，中国 2-1 逆转朝鲜（该场为主帅米利西奇的「帅位之战」）；中国媒体普遍提醒「90 分钟内顶住朝鲜高强度逼抢、避免被反击打穿」是本场取胜前提。',
            '日本女足（FIFA 第 8，东道主）：4 战全胜、24 球 0 失球（8-0 泰国、8-0 越南、4-0 中国台北、4-0 菲律宾），场均 6 球；宝田沙织 6 球领跑射手榜、神谷千菜前 4 场成年国家队比赛场场进球；门将与后防持续轮换，浅野菜摘预计半决赛首发，中场由盐越柚步、宝田沙织、柳濑枫菜构成。',
            '韩国女足：小组赛 5-0 缅甸、6-0 孟加拉国、1-1 朝鲜，以小组第二出线，1/4 决赛 6-3 乌兹别克斯坦（尹秀贞帽子戏法、崔宥利两球），时隔 8 年重返亚运四强；本届 4 战入 18 球失 4 球，但 1/4 决赛单场丢 3 球显示防线不稳。',
            '日韩交锋：A 级赛事韩国 4 胜 12 平 20 负全面落后，2015 年后再未击败日本，2026 年 3 月亚洲杯半决赛日本 4-1 大胜；韩国主帅申尚宇赛前表示「目标是决赛、改变奖牌颜色」，球队优势仅在进攻端的爆发力与反击速度。',
        ],
        'next_title': '后续赛程（淘汰赛）',
        'next': [
            ('2026-09-29', '朝鲜女 vs 中国女', '半决赛（本日）'),
            ('2026-09-29', '日本女 vs 韩国女', '半决赛（本日）'),
            ('2026-10-02', '三四名决赛（两场半决赛负者）', '决赛日'),
            ('2026-10-02', '冠亚军决赛（两场半决赛胜者）', '决赛日'),
        ],
        'next_note': '决赛与三四名决赛定于 2026 年 10 月 2 日（亚运会女足冠亚军决赛日）；具体开球时间以亚奥理事会与组委会官方公布为准。',
    },
    '日联赛杯': {
        'title': '2026/27 J 联赛 YBC 卢万杯 · 第二轮',
        'src': '赛制与对阵：J.LEAGUE 官方 / 懂球帝 / 7M 体育资料库 ｜ 赛程与赔率：网易彩票',
        'rules': [
            '卢万杯（YBC Levain Cup）为 J1/J2/J3 三级俱乐部混编参加的单场淘汰杯赛，2026/27 赛季共约 60 队参赛，赛制为三轮淘汰后进入半准决赛及以后阶段。',
            '首轮 22 场比赛已于 9 月 7-9 日结束（跨级别爆冷：鸟取飞翔 3-1 淘汰 J2 榜首 RB 大宫松鼠、FC 大阪 3-0 甲府风林、金泽塞甘、岐阜 FC、北九州向日葵、熊本深红等晋级）。',
            '第二轮 16 场于本日（9 月 29 日）一天内进行，浦和红钻、广岛三箭、川崎前锋、横滨水手等 J1 球队自此轮起首次亮相；第二轮为单场决胜，90 分钟战平直接点球决胜。',
            '第二轮 16 场胜者晋级 10 月 14 日进行的第三轮；本日竞彩仅投放其中 4 场（藤枝 MYFC vs 大阪樱花、枥木城 vs 广岛三箭、富山胜利 vs 浦和红钻、山形山神 vs 横滨水手），均为 J 联赛低级别主队对阵 J1 客队。',
        ],
        'groups': [],
        'impact_title': '本日对阵 · 晋级形势',
        'impact_note': '单场淘汰制：90 分钟战平直接进入点球决胜，胜者晋级 10 月 14 日第三轮；J1 客队普遍存在轮换与「尽快解决战斗」倾向，平局后点球是小比分走势的主要来源。',
        'ctx_title': '本日 4 场对阵背景',
        'league_ctx': [
            '藤枝 MYFC vs 大阪樱花（19:00）：大阪樱花为 J1 球队、本轮首次亮相，阵容深度与个人能力占优；藤枝 MYFC 经首轮晋级、主场作战，主要依靠紧凑防守与快速反击争取爆冷。',
            '枥木城 vs 广岛三箭（19:00，CITY FOOTBALL STATION）：广岛三箭为 J1 强队且本轮首次亮相，竞彩客胜低至 1.12、让两球，市场给出当日最大实力差；枥木城依靠主场氛围与单场淘汰的不确定性搏冷。',
            '富山胜利 vs 浦和红钻（19:00）：浦和红钻为 J1 传统豪门、亚冠冠军球队，本轮首次亮相；富山胜利主场迎战，让球盘仅为客队让一球，是三场「低级别主队 vs J1 客队」中让球最浅的一场。',
            '山形山神 vs 横滨水手（19:00，NDsoft 山形体育场）：横滨水手为 J1 进攻型球队，客场让一球；山形山神主场以整体防守和定位球见长，若能在前 30 分钟不失球，比赛将进入其擅长的消耗节奏。',
            '赛制提示：第二轮 16 场同日开打，J1 球队需兼顾联赛与后续杯赛，轮换幅度普遍较大，是判断比分时最重要的变量。',
        ],
        'next_title': '后续赛程（第二轮 16 场对阵 · 本日）',
        'next': [
            ('2026-09-29', '松本山雅 vs 新泻天鹅', '第二轮'),
            ('2026-09-29', '金泽塞甘 vs 清水心跳', '第二轮'),
            ('2026-09-29', '藤枝 MYFC vs 大阪樱花（竞彩）', '第二轮'),
            ('2026-09-29', '枥木城 vs 广岛三箭（竞彩）', '第二轮'),
            ('2026-09-29', '富山胜利 vs 浦和红钻（竞彩）', '第二轮'),
            ('2026-09-29', '山形山神 vs 横滨水手（竞彩）', '第二轮'),
            ('2026-09-29', '岐阜 FC vs 横滨 FC', '第二轮'),
            ('2026-09-29', '北海道札幌 vs 冈山绿雉', '第二轮'),
            ('2026-09-29', '北九州向日葵 vs 名古屋鲸鱼', '第二轮'),
            ('2026-09-29', '熊本深红 vs 川崎前锋', '第二轮'),
            ('2026-09-29', '磐田喜悦 vs 千叶市原', '第二轮'),
            ('2026-09-29', 'FC 大阪 vs 福冈黄蜂', '第二轮'),
            ('2026-09-29', '鸟栖砂岩 vs 东京绿茵', '第二轮'),
            ('2026-09-29', '鸟取飞翔 vs 长崎成功丸', '第二轮'),
            ('2026-09-29', '爱媛 FC vs FC 东京', '第二轮'),
            ('2026-09-29', '福岛联 vs 水户蜀葵', '第二轮'),
            ('2026-10-14', '第三轮（16 场胜者参加）', '第三轮'),
            ('待官方公布', '半准决赛及以后阶段', '淘汰赛'),
        ],
        'next_note': '第二轮 16 场于 2026 年 9 月 29 日进行（90 分钟战平直接点球决胜），胜者晋级 10 月 14 日第三轮；半准决赛及以后阶段的日期与参赛队以 J.LEAGUE 官方公布为准。',
    },
    '国际赛': {
        'title': '国际友谊赛 · 9 月国际比赛日',
        'src': '赛程与赔率：网易彩票 ｜ 球队近况与伤停：500 彩票 / 球迷屋 / 出奇体育等公开赛前报道',
        'rules': [
            '国际友谊赛为国际足联认定的非正式比赛，不计入世界杯或洲际杯预选赛积分，无积分榜与升降级。',
            '换人名额按国际足联现行规则通常为 5 人次（含中场），双方以磨合阵容、考察新人为主要目的，轮换幅度普遍较大。',
            '本日两场：周二002 澳大利亚 vs 巴西（布里斯班，两队本月第二场热身）与周二015 美国 vs 智利（圣路易斯）。',
        ],
        'groups': [],
        'impact_title': '本日对阵 · 比赛性质',
        'impact_note': '友谊赛胜负不影响任何积分与排名，但影响阵容试验与球员状态评估；竞猜角度需重点考虑轮换幅度、比赛强度与热身属性。',
        'ctx_title': '双方近况与伤停',
        'league_ctx': [
            '澳大利亚 vs 巴西（布里斯班，本日 18:00）：9 月 25 日首战澳大利亚主场 1-1 巴西（伊兰昆达第 68 分钟任意球破门，拉扬补时头球扳平）。澳大利亚近 6 场友谊赛 0 胜 2 平 4 负、进 3 失 9，但主场近 6 场 3 胜 3 平保持不败；伤停方面，中场沃尔帕托、特里温与后卫伯吉斯、乔丹·博斯缺阵。',
            '巴西近 6 场友谊赛 3 胜 2 平 1 负（进 14 失 8），近 6 个客场 2 胜 2 平 2 负；首战控球 65%、射正 5 次却仅靠补时扳平，主帅安切洛蒂本场预计做出约 7 处调整，奥塔维奥有望完成国家队首秀，维尼修斯继续坐镇左路。两队历史 12 次交手，澳大利亚 1 胜 3 平 8 负。',
            '美国 vs 智利（圣路易斯）：美国（FIFA 第 16）上一场主场 4-1 大胜秘鲁，全队无核心伤停，波切蒂诺麾下 17 岁阿尔伯特造点、16 岁沙利文登场，年轻化阵容主场作战体能与氛围占优。',
            '智利（FIFA 第 49）近况低迷，上一场 0-1 负加拿大且两度被罚下、长时间 9 人应战；本场队长苏亚索（两黄一红）与前锋塞佩达（直红）双双停赛，阿拉韦纳等主力伤缺，攻防两端人员折损严重。',
            '赔率结构：澳大利亚受让一球（+1）返还 1.80、巴西 -1 让球 1.80，客胜 1.23，市场倾向巴西但让球盘留有悬念；美国主胜 1.35、让一球 2.13，市场对美国取胜信心较高。',
        ],
        'next_title': '后续安排',
        'next': [
            ('2026 年 10 月国际比赛日', '双方后续热身赛安排', '友谊赛'),
            ('2026 年 11 月国际比赛日', '双方后续热身赛安排', '友谊赛'),
        ],
        'next_note': '双方后续热身赛安排以各自足协官方公布为准。',
    },
    '欧国联': {
        'title': '2026-27 欧洲国家联赛 · 联赛阶段第 2 轮',
        'src': '积分榜来源：第 1 轮赛果汇总（直播吧 / 搜狐体育 / 网易体育，2026-09-27）｜ 赛程与赔率：网易彩票 ｜ 赛制：欧足联（UEFA）',
        'rules': [
            '赛事为第 5 届欧洲国家联赛，共 54 队参赛、分 A/B/C/D 四个级别；A 级 4 组每组 4 队，B 级 4 组每组 4 队，C 级 4 组每组 4 队，D 级 2 组每组 3 队。',
            '本日为联赛阶段第 2 轮：A 级 A3 组、B 级 B1 组、C 级 C3 组与 C4 组在本日进行第二轮（各组第一轮已于 9 月 26-27 日完赛）。',
            'A 级 A3 组：西班牙、克罗地亚、英格兰、捷克（本日 捷克 vs 英格兰、西班牙 vs 克罗地亚）；B 级 B1 组：苏格兰、瑞士、斯洛文尼亚、北马其顿（本日 苏格兰 vs 瑞士、斯洛文尼亚 vs 北马其顿）；C 级 C3 组：哈萨克斯坦、斯洛伐克、法罗群岛、摩尔多瓦（本日 斯洛伐克 vs 哈萨克斯坦）；C 级 C4 组：冰岛、保加利亚、爱沙尼亚、卢森堡（本日 卢森堡 vs 冰岛、保加利亚 vs 爱沙尼亚）。',
            '赛制与晋级：各组主客双循环；A 级各组前两名晋级淘汰赛阶段（8 强），B/C 级各组头名升级，升降级附加赛与 D 级合并细则以欧足联官方公布为准。',
        ],
        'groups': [
            {'name': 'A 级第 3 组（第 1 轮后）', 'teams': [
                ('西班牙', 1, 1, 0, 0, 3, 2, 3),
                ('克罗地亚', 1, 1, 0, 0, 2, 1, 3),
                ('英格兰', 1, 0, 0, 1, 2, 3, 0),
                ('捷克', 1, 0, 0, 1, 1, 2, 0)],
             'note': '首轮：英格兰主场 2-3 遭西班牙逆转（凯恩破门并射失点球，巴埃纳、奥亚萨瓦尔替补连入两球），捷克客场 1-2 负克罗地亚。本日捷克 vs 英格兰、西班牙 vs 克罗地亚：西班牙与克罗地亚同为 3 分直接对话争夺榜首，英格兰、捷克均需止跌。'},
            {'name': 'B 级第 1 组（第 1 轮后）', 'teams': [
                ('瑞士', 1, 1, 0, 0, 3, 0, 3),
                ('苏格兰', 1, 0, 1, 0, 0, 0, 1),
                ('斯洛文尼亚', 1, 0, 1, 0, 0, 0, 1),
                ('北马其顿', 1, 0, 0, 1, 0, 3, 0)],
             'note': '首轮：瑞士客场 3-0 完胜北马其顿（阿姆杜尼两球两助），苏格兰 0-0 平斯洛文尼亚（17 次射门未破门）。本日苏格兰 vs 瑞士为榜首之争，斯洛文尼亚 vs 北马其顿为双方争取首胜的直接对话；B 级小组头名可直接升入 A 级。'},
            {'name': 'C 级第 3 组（第 1 轮后）', 'teams': [
                ('斯洛伐克', 1, 1, 0, 0, 2, 0, 3),
                ('法罗群岛', 1, 0, 1, 0, 1, 1, 1),
                ('哈萨克斯坦', 1, 0, 1, 0, 1, 1, 1),
                ('摩尔多瓦', 1, 0, 0, 1, 0, 2, 0)],
             'note': '首轮：斯洛伐克主场 2-0 胜摩尔多瓦（施兰茨、杜达进球），哈萨克斯坦客场 1-1 平法罗群岛。斯洛伐克本日主场取胜即可两连胜领跑，并扩大 C3 组头名（直接升级）的领先优势。'},
            {'name': 'C 级第 4 组（第 1 轮后）', 'teams': [
                ('卢森堡', 1, 1, 0, 0, 2, 1, 3),
                ('冰岛', 1, 0, 1, 0, 1, 1, 1),
                ('爱沙尼亚', 1, 0, 1, 0, 1, 1, 1),
                ('保加利亚', 1, 0, 0, 1, 1, 2, 0)],
             'note': '首轮：卢森堡客场 2-1 逆转保加利亚（蒂尔第 66 分钟制胜球）暂列小组第一，冰岛 1-1 平爱沙尼亚。本日卢森堡 vs 冰岛为榜首与追赶者的直接较量，保加利亚 vs 爱沙尼亚则是两队止跌保级的关键一战。'},
        ],
        'impact_title': '本日对阵 · 小组晋级形势',
        'impact_note': '联赛阶段第 2 轮：胜 3 分、平 1 分、负 0 分。本日 7 场均为组内第二轮对话——A3 组前两名晋级淘汰赛，B1 组小组头名可直接升级；C3、C4 组头名同样握有升级主动权，各组第二轮结果将基本勾勒出半程格局。',
        'ctx_title': '本日对阵 · 分组与看点',
        'league_ctx': [
            '捷克 vs 英格兰（A3）：英格兰首轮主场 2-3 遭西班牙逆转，媒体口径为残阵出击、大面积伤病；捷克 1-2 负克罗地亚。英格兰客胜赔率仅 1.20、让一球 1.73，若再度失分将基本失去争夺小组前两名的主动权。',
            '西班牙 vs 克罗地亚（A3）：两队首轮同取 3 分（西班牙 3-2 胜英格兰、克罗地亚 2-1 客胜捷克），本场胜者独占榜首；西班牙各项赛事不败已延续至 39 场，克罗地亚 41 岁的莫德里奇首轮仍有进球。',
            '苏格兰 vs 瑞士（B1）：瑞士首轮客场 3-0 完胜北马其顿，但扎卡、恩博洛等核心因疫苗相关手续缺席，本场人员仍不整；苏格兰首轮 17 次射门 0 球，进攻效率是主场最大的疑问，竞彩给瑞士客胜 1.74。',
            '斯洛文尼亚 vs 北马其顿（B1）：北马其顿首轮 0 射正、0-3 惨败，近 4 场 2 平 2 负；斯洛文尼亚首轮靠奥布拉克力保 0-0，谢什科等攻击手缺席，两队均急需首胜，主胜 1.49 与让一球 2.70 之间存在一定预期差。',
            '斯洛伐克 vs 哈萨克斯坦（C3）：斯洛伐克首轮主场 2-0 胜摩尔多瓦，哈萨克斯坦客场 1-1 平法罗群岛且赛前行程受阻；主胜 1.18、让一球 1.73，是本日欧国联中主客实力差最悬殊的一场。',
            '卢森堡 vs 冰岛（C4）：卢森堡首轮客场 2-1 逆转保加利亚列小组第一，冰岛 1-1 平爱沙尼亚；冰岛客胜 2.14 略受机构青睐，但卢森堡近年在欧国联主场多次掀翻排名更高的对手，是本日「让球方向与积分形势背离」风险最高的一场。',
            '保加利亚 vs 爱沙尼亚（C4）：保加利亚首轮 1-2 被卢森堡逆转且队长伤停，机构数据降温；爱沙尼亚伤病严重、可用人手紧缺。两队均需止跌，主胜 1.52 但让一球 2.76 偏高，平局是主要防范方向。',
        ],
        'next_title': '后续赛程（联赛阶段）',
        'next': [
            ('2026-09-29', '联赛阶段第 2 轮（A3 / B1 / C3 / C4 四组）', '本日'),
            ('2026 年 10 月国际比赛日', '联赛阶段第 3-4 轮', 'A/B/C/D 级'),
            ('2026 年 11 月国际比赛日', '联赛阶段第 5-6 轮（各级别小组收官）', 'A/B/C/D 级'),
            ('2027 年 3 月', 'A 级淘汰赛阶段（8 强 / 半决赛 / 决赛）与升降级附加赛', '淘汰赛阶段'),
        ],
        'next_note': '欧国联联赛阶段按 9 月、10 月、11 月三个国际比赛日窗口推进；具体日期与对阵以欧足联官方赛程为准。',
    },
}


def cup_card(lg, ms):
    """杯赛日第五节：赛制规则 + 小组出线形势 + 参赛队联赛处境 + 后续赛程。"""
    cfg = CUP_EXTRA[lg]
    o = []
    o.append(f'    <h4>{esc(lg)} <span style="font-weight:400;font-size:0.78rem;color:var(--muted);">· {esc(cfg["title"])}</span></h4>')
    o.append(f'    <div class="league-src">{esc(cfg["src"])}</div>')
    o.append('    <ul style="margin:0.35rem 0 0.7rem;padding-left:1.15rem;font-size:0.82rem;line-height:1.8;">'
             + ''.join(f'<li>{esc(x)}</li>' for x in cfg['rules']) + '</ul>')
    for g in cfg['groups']:
        o.append(f'    <div style="margin-top:0.55rem;"><div class="impact-title">{esc(g["name"])} 积分榜</div>')
        o.append('      <table class="league-tbl standings">')
        o.append('        <tr><th>#</th><th>球队</th><th>赛</th><th>胜</th><th>平</th><th>负</th>'
                 '<th>进</th><th>失</th><th>净</th><th>分</th></tr>')
        for i, t in enumerate(g['teams'], 1):
            name, p, w, dd, l, gf, ga, pts = t
            zone = 'zone-eu' if i <= 2 else ''
            gdt = '0' if gf - ga == 0 else f'{gf - ga:+d}'
            o.append(f'        <tr class="{zone}"><td>{i}</td>'
                     f'<td>{esc(name)}</td>'
                     f'<td>{p}</td><td>{w}</td><td>{dd}</td><td>{l}</td>'
                     f'<td>{gf}</td><td>{ga}</td><td>{gdt}</td>'
                     f'<td class="pts">{pts}</td></tr>')
        o.append('      </table>')
        o.append(f'      <p class="league-note">{esc(g["note"])}</p>')
        o.append('    </div>')
    o.append('    <div class="league-impact">')
    o.append('      <div class="impact-title">' + esc(cfg.get('impact_title', '本日对阵 · 出线影响')) + '</div>')
    for m in ms:
        o.append(f'      <div class="impact-row"><span class="tag tag-blue">{esc(m["matchNumStr"])}</span> '
                 f'{esc(m["home"])} vs {esc(m["away"])} · '
                 + esc(cfg.get('impact_note', '小组赛阶段：胜者 3 分领跑小组，'
                                              '战平则直接点球决胜（点球胜方额外 1 分）。'))
                 + '</div>')
    o.append('    </div>')
    o.append('    <div class="league-impact">')
    o.append('      <div class="impact-title">' + esc(cfg.get('ctx_title', '参赛队联赛处境')) + '</div>')
    for x in cfg['league_ctx']:
        o.append(f'      <div class="impact-row">{esc(x)}</div>')
    o.append('    </div>')
    o.append('    <div class="league-impact">')
    o.append('      <div class="impact-title">' + esc(cfg.get('next_title', '后续赛程（小组赛下一批）')) + '</div>')
    o.append('      <div class="table-wrap"><table class="history-table"><thead>'
             '<tr><th>日期</th><th>对阵</th><th>分组</th></tr></thead><tbody>'
             + ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in cfg['next'])
             + '</tbody></table></div>')
    o.append('      <p class="league-note">'
             + esc(cfg.get('next_note', '小组赛第三轮预计于 2026 年 11 月国际比赛日后进行，具体赛程以官方公布为准。'))
             + '</p>')
    o.append('    </div>')
    return o


def _half_line(half, full):
    """半场比分只在且仅在自洽时给出（源数据存在客主颠倒，宁可留空也不出错）。"""
    mh = re.match(r'(\d+)\s*:\s*(\d+)', half or '')
    mf = re.match(r'(\d+)\s*:\s*(\d+)', full or '')
    if not (mh and mf):
        return ''
    h, a = int(mh.group(1)), int(mh.group(2))
    fh, fa = int(mf.group(1)), int(mf.group(2))
    if h <= fh and a <= fa:
        return f'{h}-{a}'
    if a <= fh and h <= fa:
        return f'{a}-{h}'
    return ''


def _h2h_col(rec, label, sub):
    """一组交锋汇总：标题 + 胜平负大数 + 进失/赢盘/大球。"""
    if not rec or not rec.get('n'):
        return ''
    w, d, l = rec.get('w'), rec.get('d'), rec.get('l')
    big = (f'<div class="h2h-wdl"><b class="w">{w}</b>胜<b class="d">{d}</b>平'
           f'<b class="l">{l}</b>负</div>' if None not in (w, d, l) else '')
    bits = []
    if rec.get('gf') is not None and rec.get('ga') is not None:
        bits.append(f'进 {rec["gf"]} 失 {rec["ga"]}')
    for lab, key in (('赢盘', 'plate_rate'), ('大球', 'big_rate')):
        v = rec.get(key)
        if isinstance(v, (int, float)):
            bits.append(f'{lab} {v:g}%')
    sub_txt = ' · '.join(x for x in (f'近 {rec["n"]} 场', sub) if x)
    return (f'<div class="h2h-col"><div class="h2h-col-h">{esc(label)}'
            f'<span>{esc(sub_txt)}</span></div>{big}'
            f'<div class="h2h-col-sub">{esc(" · ".join(bits))}</div></div>')


def h2h_block(m, hh):
    """历史交锋：两组口径（最近交锋 / 同联赛交锋）+ 逐场表（站内赛果库，带半场）。

    两组并列是本板块的重点：只给「全部赛事」会让人误以为杯赛/欧战也算联赛交手，
    只给「同联赛」又常常样本太少（小球会一年只有 1-2 次）。两个口径一起看才准确。
    """
    mt = (HC.get(m.get('matchNumStr')) or {}).get('meeting') or {}
    side = mt.get('home') or mt.get('guest') or {}
    lg = m.get('league') or ''

    def pick(pre):
        for k in (pre + '12', pre + '6'):
            r = side.get(k) or {}
            if r.get('n'):
                return r
        return {}

    all_rec = pick('all')
    lg_rec = pick('lg')
    cols = (_h2h_col(all_rec, '最近交锋', '不限赛事')
            + _h2h_col(lg_rec, '同联赛交锋', lg))
    if not cols:
        return ''

    # 逐场表：同联赛在前，其余赛事在后，组内按日期倒序
    def row(x):
        hg, ag = x.get('home_goals'), x.get('away_goals')
        res = '胜' if hg > ag else ('平' if hg == ag else '负')
        col = 'var(--win)' if hg > ag else ('var(--draw)' if hg == ag else 'var(--loss)')
        full = (x.get('full') or f'{hg}:{ag}')
        half = _half_line(x.get('half'), full)
        return ('<tr>'
                f'<td class="lg">{esc(x.get("league") or "—")}</td>'
                f'<td>{(x.get("date") or "")[2:] or "—"}</td>'
                f'<td><span class="vs"><span class="th">{esc(x.get("home") or m["home"])}</span>'
                f'<span class="sc">{esc(full.replace(":", "-"))}</span>'
                f'<span class="ta">{esc(x.get("away") or m["away"])}</span></span></td>'
                f'<td>{esc(half) or "—"}</td>'
                f'<td style="color:{col};font-weight:700;">{res}</td>'
                '</tr>')

    same = [x for x in hh if (x.get('league') or '') == lg and x.get('home_goals') is not None]
    other = [x for x in hh if (x.get('league') or '') != lg and x.get('home_goals') is not None]
    body = ''
    if same:
        body += f'<tr class="h2h-grp"><td colspan="5">同联赛 · {esc(lg)}</td></tr>'
        body += ''.join(row(x) for x in same[:6])
    if other:
        body += '<tr class="h2h-grp"><td colspan="5">其他赛事</td></tr>'
        body += ''.join(row(x) for x in other[:4])

    table = ''
    if body:
        table = ('<div class="table-wrap"><table class="history-table h2h-t">'
                 '<thead><tr><th class="lg">赛事</th><th>日期</th><th>对阵</th>'
                 '<th>半场</th><th>赛果</th></tr></thead>'
                 f'<tbody>{body}</tbody></table></div>')
    return '<h4>历史交锋</h4><div class="h2h-cols">' + cols + '</div>' + table


def news_html(m):
    """逐场卡片「伤停与赛前分析」：按段落渲染，避免长句堆叠。"""
    txt = (m.get('news') or '').strip()
    if not txt:
        return '<p style="font-size:0.9rem;line-height:1.8;color:var(--muted);">暂无公开伤停 / 赛前信息。</p>'
    paras = [p.strip() for p in txt.split('\n') if p.strip()]
    return '\n  '.join(
        f'<p style="font-size:0.9rem;line-height:1.8;margin:0 0 0.45rem;">{esc(p)}</p>' for p in paras)


# 关键动态词：含这些的情报排前（战意/伤停/首发/换帅才是「关键因素」）
_INTEL_PRIORITY = ('告别', '伤', '缺', '停赛', '首发', '主帅', '离队', '退出',
                   '执教', '出战', '存疑', '恢复', '回归', '入选', '征召', '复仇')
_INTEL_SUMMARY_CHARS = 190


def intel_html(m):
    """逐场卡片「赛前情报」：直播吧公开新闻，来源标题+正文摘要。"""
    arts = list(INTEL.get(m['matchNumStr']) or [])
    arts = [a for a in arts if a.get('text')]
    if not arts:
        return ''
    # 保序：抓取端已按「伤停>首发>告别战>战意>交锋」分层排好

    items = []
    for a in arts:
        title = a.get('title') or ''
        url = a.get('url') or ''
        src = a.get('source') or '直播吧'
        text = a.get('text') or ''
        # 摘要：1~2 句，按句末标点截断
        summary = text[:110]
        cut = max(summary.rfind(x) for x in ('。', '！', '？'))
        if cut > 55:
            summary = summary[:cut + 1]
        link = (f'<a href="{esc(url)}" target="_blank" rel="noopener">'
                f'{esc(title)}</a>') if url else esc(title)
        items.append(
            '<div class="intel-item">'
            f'<div class="intel-t">{link}<span class="intel-src">{esc(src)}</span></div>'
            f'<div class="intel-s">{esc(summary)}</div>'
            '</div>')
    return ('<h4>赛前情报</h4><div class="intel-list">' + ''.join(items) + '</div>')


def esc(s): return html.escape(str(s if s is not None else ''))


# ---------------- 赛前信息：伤停名单 / 比赛时段天气 ----------------
_WX_TXT = {'ok': '正常', 'warn': '需留意', 'bad': '恶劣'}


def weather_chip(m):
    """卡片头部天气 chip：当地比赛时段气温·降雨概率·风速（Open-Meteo）。"""
    w = WEA.get(m.get('matchNumStr') or '')
    if not w:
        return ''
    g = w.get('grade') or 'ok'
    tip = ''
    if g == 'bad':
        if (w.get('pop') or 0) >= 70:
            tip = '雨战：地面传控与门将脱手风险上升，进球预期偏保守'
        elif (w.get('wind') or 0) >= 35:
            tip = '大风：长传与远射轨迹受影响'
    elif g == 'warn':
        tip = '小雨或阵风，影响有限'
    _kind = '实况' if TODAY < datetime.date.today().isoformat() else '预报'
    title = f'当地 18:00-23:00 逐时{_kind}（Open-Meteo，更新 {WEA_AT}）' + (f'｜{tip}' if tip else '')
    label = f'🌦 {esc(w.get("city") or "")} {w.get("t_min"):.0f}~{w.get("t_max"):.0f}℃'
    label += f' · 降雨 {w.get("pop") or 0}%'
    if (w.get('rain') or 0) >= 0.1:
        label += f'（{w.get("rain")}mm）'
    label += f' · 风 {w.get("wind"):.0f}km/h'
    return f'<span class="wx-chip wx-{g}" title="{esc(title)}">{label}</span>'


def _fmt_abs(arr, maxn):
    shown = arr[:maxn]
    items = '、'.join(
        f'{esc(p["name"])}' + (f'（{esc(p["reason"])}）' if p.get('reason') else '')
        for p in shown)
    return items, ('等' if len(arr) > len(shown) else '')


def _inj_line(name):
    """单队伤停行：缺阵 A（膝）、B（腿筋）等 12 人；存疑 C（大腿）。"""
    rec = INJ.get(name)
    if not rec:
        return ''
    outs = [p for p in (rec.get('out') or []) if p.get('name')]
    doubs = [p for p in (rec.get('doubtful') or []) if p.get('name')]
    if not outs and not doubs:
        return ''
    seg = []
    if outs:
        items, more = _fmt_abs(outs, 6)
        seg.append(f'缺阵 <b>{len(outs)}</b> 人：{items}{more}')
    if doubs:
        items, more = _fmt_abs(doubs, 4)
        seg.append(f'出战存疑：{items}{more}')
    return (f'<div class="inj-row"><span class="inj-team">{esc(name)}</span>'
            f'<span class="inj-list">{"；".join(seg)}</span></div>')


def _lin_row(rec, played=False):
    """lineups.json 的单队行 + 首发折叠块。"""
    if not rec:
        return '', ''
    outs = [p for p in (rec.get('out') or []) if p.get('name')]
    doubs = [p for p in (rec.get('doubt') or []) if p.get('name')]
    susps = [p for p in (rec.get('susp') or []) if p.get('name')]
    fm = f'<em class="inj-fm">{esc(rec["formation"])}</em>' if rec.get('formation') else ''
    seg = []
    if outs:
        items, more = _fmt_abs(outs, 6)
        seg.append(f'缺阵 <b>{len(outs)}</b> 人：{items}{more}')
    if susps:
        items, more = _fmt_abs(susps, 3)
        seg.append(f'停赛：{items}{more}')
    if doubs:
        items, more = _fmt_abs(doubs, 4)
        seg.append(f'出战存疑：{items}{more}')
    row = ''
    if seg:
        row = (f'<div class="inj-row"><span class="inj-team">{esc(rec.get("team"))}{fm}</span>'
               f'<span class="inj-list">{"；".join(seg)}</span></div>')
    xi = rec.get('xi') or []
    detail = ''
    if len(xi) >= 10:
        names = '、'.join(f'{p["no"]} {esc(p["name"])}' for p in xi)
        head = esc(rec.get('team')) + (' 首发' if played else ' 预计首发')
        if rec.get('formation'):
            head += f'（{esc(rec["formation"])}）'
        detail = (f'<details class="inj-xi"><summary>{head}</summary>'
                  f'<div class="inj-xi-in">{names}</div></details>')
    return row, detail


_SRC_NAME = {'德甲': '德甲官方 Team News', '荷甲': 'FCUpdate 荷甲'}


def _hk_row(rec):
    """香港赛马会赛前简报的单队行（只有缺阵/停赛/存疑，无首发名单）。"""
    if not rec:
        return ''
    outs = [p for p in (rec.get('out') or []) if p.get('name')]
    susps = [p for p in (rec.get('susp') or []) if p.get('name')]
    doubs = [p for p in (rec.get('doubt') or []) if p.get('name')]
    seg = []
    if outs:
        items, more = _fmt_abs(outs, 6)
        seg.append(f'缺阵 <b>{len(outs)}</b> 人：{items}{more}')
    if susps:
        items, more = _fmt_abs(susps, 3)
        seg.append(f'停赛：{items}{more}')
    if doubs:
        items, more = _fmt_abs(doubs, 4)
        seg.append(f'出战存疑：{items}{more}')
    if not seg:
        return ''
    return (f'<div class="inj-row"><span class="inj-team">{esc(rec.get("team"))}</span>'
            f'<span class="inj-list">{"；".join(seg)}</span></div>')


def _hc_inj_row(m, side, team):
    """红彩赛前名单的单队行（带位置与伤情）；status: out 缺阵 / suspended 停赛 / doubt 存疑。"""
    items = (hc_of(m).get('injuries') or {}).get('home' if side == 'home' else 'guest') or []
    if not items:
        return ''

    def _pick(st):
        got = []
        for p in items:
            if p.get('status') != st or not p.get('name'):
                continue
            reason = '·'.join(x for x in (p.get('position'), p.get('state')) if x)
            got.append({'name': p['name'], 'reason': reason})
        return got

    outs, susps, doubs = _pick('out'), _pick('suspended'), _pick('doubt')
    seg = []
    if outs:
        it, more = _fmt_abs(outs, 6)
        seg.append(f'缺阵 <b>{len(outs)}</b> 人：{it}{more}')
    if susps:
        it, more = _fmt_abs(susps, 3)
        seg.append(f'停赛：{it}{more}')
    if doubs:
        it, more = _fmt_abs(doubs, 4)
        seg.append(f'出战存疑：{it}{more}')
    if not seg:
        return ''
    return (f'<div class="inj-row"><span class="inj-team">{esc(team)}</span>'
            f'<span class="inj-list">{"；".join(seg)}</span></div>')


def injury_html(m):
    """逐场卡片的结构化伤停与预计首发（无数据时返回空串，回退到新闻段落）。

    每队单独挑源：Lineups Today（有首发名单）→ 香港赛马会简报（日韩/沙特等无首发源）
    → 德甲/荷甲官方伤停。三个源覆盖的联赛基本不重叠，逐队兜底不会互相覆盖。
    """
    num = m.get('matchNumStr') or ''
    lin = LIN.get(num) or {}
    hk = HJ.get(num) or {}
    played = bool(lin.get('played'))
    rows = dets = ''
    used = []
    for side in ('home', 'away'):
        team = m.get('home') if side == 'home' else m.get('away')
        r, d = _lin_row(lin.get(side), played)
        if r or d:
            rows += r
            dets += d
            if 'lin' not in used:
                used.append('lin')
            continue
        rr = _hk_row(hk.get(side))
        if rr:
            rows += rr
            if 'hk' not in used:
                used.append('hk')
            continue
        ri = _inj_line(team)
        if ri:
            rows += ri
            if 'inj' not in used:
                used.append('inj')
            continue
        rh = _hc_inj_row(m, side, team)
        if rh:
            rows += rh
            if 'hc' not in used:
                used.append('hc')
    if not rows and not dets:
        return ''
    label = {'lin': 'Lineups Today 赛前名单', 'hk': '香港赛马会赛前简报',
             'inj': '德甲 / 荷甲官方伤停', 'hc': '网易红彩赛前名单'}
    if 'inj' in used:
        lgs = [lg for lg in ('德甲', '荷甲')
               if (INJ.get(m.get('home')) or {}).get('league') == lg
               or (INJ.get(m.get('away')) or {}).get('league') == lg]
        if lgs:
            label['inj'] = ' / '.join(_SRC_NAME.get(lg, lg) for lg in lgs)
    src = '伤停与阵容：' + ' / '.join(label[x] for x in used)
    at = ' ｜ '.join(x for x in (LIN_AT if 'lin' in used else '',
                                 HKJ_AT if 'hk' in used else '') if x)
    if at:
        src += f' ｜ 更新 {at}'
    return f'<div class="inj-block">{rows}{dets}<div class="inj-src">{esc(src)}</div></div>'

# ---------------- 红彩：统计对比 / 盘路 / 进球时段 / 裁判 / 赛前分析 ----------------
# 数据对比只留六项核心指标；(字段, 名称, 单位, 是否越低越好)
_HC_CORE = (
    ('possession', '控球', '%', False), ('shots', '射门', '', False),
    ('shots_against', '被射门', '', True), ('corners', '角球', '', False),
    ('attack_eff', '进攻效率', '', False), ('defense_eff', '防守效率', '', True),
)
_HC_DISH = (
    ('home6', '主场近6'), ('home12', '主场近12'),
    ('all6', '全部近6'), ('all12', '全部近12'),
    ('lg6', '同联赛6'), ('lg12', '同联赛12'),
    ('home_lg6', '主+联赛6'), ('home_lg12', '主+联赛12'),
)
_HC_BAND = ('1-15′', '16-30′', '31-45′', '46-60′', '61-75′', '76-90′')


def hc_of(m):
    return HC.get(m.get('matchNumStr') or '') or {}


def _hcf(v, unit=''):
    if isinstance(v, (int, float)):
        return f'{v:g}{unit}'
    return '—'


def _hc_seq(seq):
    """胜平负序列 → 着色小字。"""
    zh = {'W': ('胜', 'win'), 'D': ('平', 'draw'), 'L': ('负', 'loss')}
    out = []
    for c in str(seq or ''):
        if c in zh:
            t, cls = zh[c]
            out.append(f'<span style="display:inline-block;min-width:1.05em;text-align:center;'
                       f'color:var(--{cls});font-size:0.72rem;">{t}</span>')
    return ''.join(out)


def hc_stats_block(m):
    """红彩赛季场均：只留六项核心指标做双向条，看的是势能差，不再逐项铺数。"""
    hc = hc_of(m)
    st = hc.get('stats') or {}
    hs, as_ = st.get('home') or {}, st.get('away') or {}
    if not (hs or as_):
        return ''
    items = ''
    # 分两类记：正向指标进「占优」，防守类（越低越好）进「防守端更好」
    adv_h, adv_a, def_h, def_a = [], [], [], []
    for k, label, unit, low_better in _HC_CORE:
        hv, av = hs.get(k), as_.get(k)
        if not isinstance(hv, (int, float)) or not isinstance(av, (int, float)):
            continue
        lp = hv / ((hv + av) or 1) * 100
        hb = hv < av if low_better else hv > av
        ab = av < hv if low_better else av > hv
        if hb:
            (def_h if low_better else adv_h).append(label)
        elif ab:
            (def_a if low_better else adv_a).append(label)
        items += (
            '<div class="cmp-item">'
            f'<span class="cmp-v h{" on" if hb else ""}">{_hcf(hv, unit)}</span>'
            f'<span class="cmp-k">{esc(label)}</span>'
            f'<span class="cmp-v a{" on" if ab else ""}">{_hcf(av, unit)}</span>'
            f'<div class="cmp-track"><i class="l" style="width:{lp:.1f}%"></i>'
            f'<i class="r" style="width:{100 - lp:.1f}%"></i></div>'
            '</div>'
        )
    if not items:
        return ''
    segs = []
    for team, adv, dfd in ((m['home'], adv_h, def_h), (m['away'], adv_a, def_a)):
        bits = []
        if adv:
            bits.append(f'{"、".join(adv[:3])}占优')
        if dfd:
            bits.append(f'防守端更好（{"、".join(dfd[:2])}）')
        if bits:
            segs.append(f'{esc(team)}{"，".join(bits)}')
    note = '；'.join(segs) + '。' if segs else '六项势能基本相当。'
    return ('<h4>数据对比</h4><div class="cmp-list">' + items + '</div>'
            f'<p class="cmp-note">{note}</p>')


def hc_goal_block(m):
    """红彩进球时段：六段热力条，只表达威胁集中在哪一段，不列进失四列数。"""
    hc = hc_of(m)
    gd = hc.get('goal_dist') or {}
    if not gd:
        return ''

    def cells(side, cls):
        arr = (gd.get(side) or {}).get('scored') or []
        out = ''
        for i in range(len(_HC_BAND)):
            x = arr[i] if i < len(arr) else {}
            pct = x.get('pct') or 0
            alpha = 0.22 + min(float(pct), 45.0) / 45.0 * 0.6
            out += (f'<span class="gd-cell {cls}" style="--a:{alpha:.2f}">'
                    f'{_hcf(pct, "%")}</span>')
        return out

    def top(side):
        arr = (gd.get(side) or {}).get('scored') or []
        if not arr:
            return None
        i = max(range(len(arr)), key=lambda j: (arr[j] or {}).get('pct') or 0)
        pct = (arr[i] or {}).get('pct') or 0
        return (_HC_BAND[i], pct) if pct else None

    body = (
        '<div class="gd-list">'
        f'<div class="gd-row"><span class="gd-team">{esc(m["home"])}</span>'
        f'<div class="gd-cells">{cells("home", "h")}</div></div>'
        f'<div class="gd-row"><span class="gd-team">{esc(m["away"])}</span>'
        f'<div class="gd-cells">{cells("away", "a")}</div></div>'
        '<div class="gd-row"><span></span><div class="gd-axis">'
        + ''.join(f'<span>{b}</span>' for b in _HC_BAND)
        + '</div></div></div>'
    )
    th, ta = top('home'), top('away')
    segs = []
    if th:
        segs.append(f'{esc(m["home"])}集中在 {th[0]}（{_hcf(th[1], "%")}）')
    if ta:
        segs.append(f'{esc(m["away"])}集中在 {ta[0]}（{_hcf(ta[1], "%")}）')
    note = f'<p class="cmp-note">进球时段：{"，".join(segs)}。</p>' if segs else ''
    return '<h4>进球时段</h4>' + body + note


def hc_dish_block(m):
    """红彩盘路：两队各一条赢盘率，只留近 6 / 近 12 两个口径。"""
    hc = hc_of(m)
    dish = hc.get('dish') or {}
    if not dish:
        return ''
    rows = ''
    rates = {}
    for side, team, cls in (('home', m['home'], ''), ('away', m['away'], 'away')):
        d = dish.get(side) or {}
        a6, a12 = d.get('all6') or {}, d.get('all12') or {}
        r12 = a12.get('plate_rate')
        r6 = a6.get('plate_rate')
        if r12 is None and r6 is None:
            continue
        base = r12 if r12 is not None else r6
        rates[side] = base
        small = []
        if r12 is not None:
            small.append(f'近12 {r12}%')
        if r6 is not None:
            small.append(f'近6 {r6}%')
        rows += (
            f'<div class="dish-row {cls}">'
            f'<span class="dish-team">{esc(team)}</span>'
            '<div class="dish-track">'
            f'<div class="dish-bar"><i style="width:{max(2, min(100, int(base)))}%"></i></div>'
            f'<span class="dish-v">赢盘 {" · ".join(small)}</span>'
            '</div></div>'
        )
    if not rows:
        return ''
    note = ''
    if rates.get('home') is not None and rates.get('away') is not None:
        d = rates['home'] - rates['away']
        if abs(d) < 12:
            note = '两队赢盘率接近，盘口上无明显偏向。'
        else:
            better = m['home'] if d > 0 else m['away']
            note = f'{esc(better)}近期赢盘更稳（{abs(d)} 个百分点）。'
    return ('<h4>盘路走势</h4><div class="dish-list">' + rows + '</div>'
            + (f'<p class="cmp-note">{note}</p>' if note else ''))


def hc_ref_block(m):
    """红彩裁判：生涯执法战绩 + 执法本场两队的战绩。"""
    hc = hc_of(m)
    r = hc.get('referee') or {}
    if not r.get('name'):
        return ''
    segs = [f'主裁判 <b>{esc(r["name"])}</b>']
    car = r.get('career') or {}
    if car:
        segs.append(f'近 {car.get("n")} 场 主队 {car.get("w")}胜{car.get("d")}平{car.get("l")}负')
        avg = ' · '.join(f'{lab} {car.get(k)}' for lab, k in
                         (('场均黄牌', 'yellow'), ('红牌', 'red'), ('点球', 'pen'))
                         if car.get(k) is not None)
        if avg:
            segs.append(avg)
    for key, team in (('by_home', m['home']), ('by_away', m['away'])):
        b = r.get(key) or {}
        if b:
            segs.append(f'执法 {esc(team)} {b.get("n")} 场 '
                        f'{b.get("w")}胜{b.get("d")}平{b.get("l")}负')
    return ('<h4>裁判执法</h4><p style="font-size:0.88rem;line-height:1.85;margin:0 0 0.5rem;">'
            + '；'.join(segs) + '</p>')


def hc_news_html(m):
    """红彩赛前分析短句（每队 2-8 条），接在伤停段落后面。"""
    hc = hc_of(m)
    ana = hc.get('analyse') or {}
    out = ''
    for key, team in (('home', m.get('home')), ('guest', m.get('away'))):
        rows = ana.get(key) or []
        if not rows:
            continue
        lis = ''.join(f'<li>{esc(x)}</li>' for x in rows)
        out += (f'<div style="margin:0.35rem 0 0.5rem;"><b>{esc(team)}</b>'
                '<ul style="margin:0.2rem 0 0 1.1em;padding:0;font-size:0.88rem;'
                f'line-height:1.8;">{lis}</ul></div>')
    return out


def rank_tag(name, rank):
    return f'{esc(name)}<sub class="rank-tag">[{esc(rank)}]</sub>' if rank is not None else esc(name)

def team_with_rank(name, rank, league=''):
    """第三节队名右下角排名小字（缺失排名时只显示队名）"""
    if rank in (None, '', '-', 0):
        return esc(name)
    r = f'第{rank}' if league in _CUP_LGS else f'联赛第{rank}'
    return f'{esc(name)}<sub class="team-rank">{esc(r)}</sub>'

_LM_CACHE = None

def league_index():
    """懒加载 7M 积分榜索引（league_data.json + 队名匹配器），供逐场卡排名回填"""
    global _LM_CACHE
    if _LM_CACHE is None:
        try:
            import _league_match as LM
            ld = json.load(open('league_data.json', encoding='utf-8')).get('leagues', {})
            _LM_CACHE = (LM, LM.build_index(ld))
        except Exception:
            _LM_CACHE = (None, None)
    return _LM_CACHE

def rank_of(team, league):
    """当前排名：7M → 腾讯 → Fox 三源依次兜底；都无则返回 None"""
    row = std_of(team, league)
    if row and row.get('rank'):
        return row['rank']
    return None

def rank_disp(team, league, fallback=None):
    """逐场卡排名展示：第N 或 -（三源都未收录时回退到 matches_data 的 home_rank/away_rank）"""
    r = rank_of(team, league) or (fallback if fallback else None)
    return f'第{r}' if r else '-'

def dash(score): return score.replace(':', '-')

def form_str(recent, n=5):
    """近期战绩：近 n 场 胜/平/负 + 进/失球。recent = [{gf,ga}, ...]（顺序不敏感）。"""
    if not recent:
        return '—'
    games = recent[-n:] if len(recent) > n else recent
    w = sum(1 for g in games if g.get('gf', 0) > g.get('ga', 0))
    d = sum(1 for g in games if g.get('gf', 0) == g.get('ga', 0))
    l = sum(1 for g in games if g.get('gf', 0) < g.get('ga', 0))
    gf = sum(g.get('gf', 0) for g in games)
    ga = sum(g.get('ga', 0) for g in games)
    return f'{w}胜{d}平{l}负（进{gf}失{ga}）'

def league_note(ms):
    """按数据挑本联赛三档看点：进球预期最高 / 冷门风险最高 / 概率最胶着。"""
    if not ms:
        return ''
    top_lam = max(ms, key=lambda m: m.get('lam_total', 0))
    ups = [(m['upset']['prob'], m) for m in ms if m.get('upset')]
    top_up = max(ups, key=lambda x: x[0])[1] if ups else None
    closest = min(ms, key=lambda m: abs(m['prob']['home'] - m['prob']['away']))
    parts = [f'进球预期最高：{top_lam["matchNumStr"]} {top_lam["home"]}vs{top_lam["away"]}（λ{top_lam["lam_total"]:.2f}）']
    if top_up:
        parts.append(f'冷门风险最高：{top_up["matchNumStr"]} {top_up["home"]}vs{top_up["away"]}（{top_up["upset"]["prob"]:.0f}%）')
    parts.append(f'最胶着：{closest["matchNumStr"]} {closest["home"]}vs{closest["away"]}（主{closest["prob"]["home"]:.0f}% / 客{closest["prob"]["away"]:.0f}%）')
    return ' · '.join(parts)

def stars_html(n):
    return f'<span style="color:var(--accent3);font-size:1.05rem;">{"★"*n}{"☆"*(5-n)}</span>'

def first_score(m):
    ts = m['top_scores']
    return (ts[0]['score'], ts[0]['prob']/100) if ts else ('1:1', 0.0)

def score_group(m, k=5):
    """概率排序比分组：单比分众数结构性退化，改为给出前 k 个比分与累计覆盖。

    退化根因（score_mode_audit.py，2577 场 walk-forward）：
      独立泊松的联合众数 = (⌊λ主⌋, ⌊λ客⌋)；λ 落在 [1,2) 时两者 floor 均为 1
      → 众数恒为 1:1。生产口径（含联赛形状混合）下 66.8% 的场次众数=1:1，
        纯泊松口径也达 49.3%。这是数学性质，不是模型没算。
      回测命中率（V3.3 生产口径，2577 场）：单比分 13.5% / Top3 覆盖 33.3% / Top5 覆盖 49.1%。
    """
    ts = m['top_scores'][:k]
    return ' · '.join(f"{dash(t['score'])} {t['prob']:.1f}%" for t in ts)


def coverage(m, k):
    return sum(t['prob'] for t in m['top_scores'][:k])


def direction_pick(m):
    """倾向 + 该倾向象限内的众数比分（2026-09-13 起**只作内部用**，不再当头条）。

    全局众数在均衡场次几乎恒为 1:1（P≈11~14%），且众数是分布单点、必然低于均值
    （回测总进球系统性低 0.90 球/场），故头条已改用 expect_score()。
    本函数仍用于：① 判定倾向；② 约束期望比分落在倾向象限内；③ 期望比分不合法时的兜底。
    返回 (倾向中文, 倾向key, 方向比分, 方向比分概率0-1, 倾向概率0-1)。
    """
    pr = SA.prob1x2(m)
    okey = SA.direction_key(m)
    olabel = {'home': '主胜', 'draw': '平局', 'away': '客胜'}[okey]
    qt = (m.get('quad_top') or {}).get(okey) or {}
    return olabel, okey, qt.get('score', '1:1'), (qt.get('prob') or 0)/100, pr[okey]/100

def total_goals_info(m):
    """总进球倾向：λ主/客独立泊松相加，算 P(≥3球)/P(≥4球) 与总量众数。

    首选比分是单一比分众数（天然偏小），总量判断以此为准——
    防止「首选1:1」被误读为小球预测。
    """
    lt = m['lam_home'] + m['lam_away']
    pois = lambda k: math.exp(-lt) * lt**k / math.factorial(k)
    p_ge3 = 1 - sum(pois(k) for k in range(3))
    p_ge4 = 1 - sum(pois(k) for k in range(4))
    if p_ge3 >= 0.58:
        tag, cls = '大球倾向', 'tag-red'
    elif p_ge3 <= 0.42:
        tag, cls = '小球倾向', 'tag-green'
    else:
        tag, cls = '均势总量', 'tag-yellow'
    mode_k = max(range(9), key=pois)
    return {'lt': lt, 'ge3': p_ge3, 'ge4': p_ge4, 'tag': tag, 'cls': cls, 'mode': mode_k}

def score_odd(m, score):
    return m['odds'].get('比分', {}).get(score)


# 半全场九宫格的配色阈值：单格均匀期望 11.1%；实测首选典型 20~28%（九格联合上限
# 约 27%，真实最频格「主/主」27.4%），沿用 1X2 的 60/45 会把最高格全判成弱。
HTFT_HI, HTFT_MID = 26.0, 20.0
# 双档覆盖低于此值时标注「分散」：1036 场回测里覆盖 <45% 的场次双档命中仅 39~43%，
# 与「随便猜最频格」差别不大，不该让读者当成有把握的单点。
HTFT_SCATTER = 45.0


def htft_info(m):
    """半全场：九格 top3 + 半场三率 + 全场三率 + 双档覆盖。

    九格单点上限低（真实最频格 27%），只看「首选」会误读成高确定；
    故同时给出半场/全场各自的倾向与双档覆盖，让依据可见。
    """
    ht = m.get('htft') or {}
    top = ht.get('top') or []
    if not top:
        return None
    half = ht.get('half') or {}
    ft = ht.get('ft') or {}
    htag, hp = '', 0.0
    for k, lab in (('home', '主'), ('draw', '平'), ('away', '客')):
        if half.get(k, 0) > hp:
            htag, hp = lab, half[k]
    ftag, fp = '', 0.0
    for k, lab in (('home', '主胜'), ('draw', '平局'), ('away', '客胜')):
        if ft.get(k, 0) > fp:
            ftag, fp = lab, ft[k]
    cover2 = ht.get('top2_cover')
    if cover2 is None and len(top) >= 2:
        cover2 = round(top[0][1] + top[1][1], 1)
    return {'top': top, 'htag': htag, 'half_p': hp, 'cells': ht.get('cells') or {},
            'half': half, 'ft': ft, 'ftag': ftag, 'ft_p': fp, 'cover2': cover2 or 0.0,
            'p1': top[0][1], 'alt': ht.get('alt'), 'cond': ht.get('cond') or {}}


def _htft_half_txt(h):
    """半场三率一行：最大者加粗。九格首选常是「主/主」，但半场大概率是平——
    把这个反差摊开，读者才不会把「主/主」当成半场就领先。"""
    half = h['half']
    if not half:
        return ''
    parts = []
    for k, lab in (('home', '主'), ('draw', '平'), ('away', '客')):
        v = half.get(k)
        if v is None:
            continue
        s = f'{lab}{v:.0f}'
        parts.append(f'<b>{s}</b>' if lab == h['htag'] else s)
    return '半场 ' + '/'.join(parts) if parts else ''


def htft_card_row(m):
    """逐场卡片「半全场」行：首选 + 另一条路 + 双档覆盖 + 半场三率 + 半场平后的走向。

    九格首选在数学与盘口上都恒落在对角（半场领先且保持），单看点会让人误读成「只会猜
    主主/客客」；这里同时给「半场没领先时最可能是什么」，把最常见的另一条分支摊开。
    """
    h = htft_info(m)
    if not h:
        return ''
    t = h['top']
    txt = f'<b>{esc(t[0][0])}</b> {_conf_tag(t[0][1], 1, HTFT_HI, HTFT_MID)}'
    if h['alt']:
        # 跨象限的另一条路（与首选半场结果不同），比同象限次选更有信息量
        txt += (f'<span style="color:var(--muted);"> ｜ 另路 {esc(h["alt"][0])} '
                f'{h["alt"][1]:.1f}%</span>')
    if h['cover2']:
        # 双档覆盖率是唯一可靠的置信刻度（1036 场回测：覆盖 30-40% → 命中 39%，
        # 70-80% → 命中 82%，单调）。覆盖不足时直接说明「分散」，不给单点错觉。
        warn = '（分散）' if h['cover2'] < HTFT_SCATTER else ''
        txt += f'<span style="color:var(--muted);"> · 双档 {h["cover2"]:.1f}%{warn}</span>'
    half_txt = _htft_half_txt(h)
    if half_txt:
        txt += f'<span style="color:var(--muted);"> · {half_txt}</span>'
    dc = h['cond'].get('draw')
    if dc:
        # 必须同时给出「前提成立后的条件概率」与「含前提的赛前概率」，否则会被误读
        _short = {'主胜': '主', '平局': '平', '客胜': '客'}.get(dc['ft'], '')
        _joint = (h['cells'] or {}).get(f'平/{_short}', 0.0)
        txt += (f'<span style="color:var(--muted);"> · 半场若平则全场{esc(dc["ft"])} '
                f'{dc["p"]:.0f}%（连半场平一起算 {_joint:.1f}%）</span>')
    else:
        if h['ftag']:
            txt += f'<span style="color:var(--muted);"> · 全场 {esc(h["ftag"])}{h["ft_p"]:.0f}%</span>'
    return (f'<div class="pred-row">\n'
            f'      <span class="pred-label">半全场:</span>\n'
            f'      <span class="pred-value">{txt}</span>\n'
            f'    </div>')


def band_prob(m, score):
    """参考比分的 ±1 球覆盖概率：P(|H-h0|<=1 且 |A-a0|<=1)，独立泊松（展示用，不参与选取）。"""
    try:
        h0, a0 = (int(x) for x in str(score).split(':'))
    except ValueError:
        return None
    lh, la = m['lam_home'], m['lam_away']
    pmf = lambda k, lam: math.exp(-lam) * lam ** k / math.factorial(k)
    pr = 0.0
    # 用去重格集合求和（边界格不可重复计数）
    cells = {(h, a) for h in range(max(0, h0 - 1), h0 + 2) for a in range(max(0, a0 - 1), a0 + 2)}
    for h, a in cells:
        pr += pmf(h, lh) * pmf(a, la)
    return pr


_LISTED_LABELS = SA.LISTED_LABELS

# 头条「命中比分」= 已对齐比分矩阵的联合众数（= top_scores[0] 里的首个列出比分）。
# 口径依据：目标函数为单场命中次数，argmax 即最优解，故不做任何"大胆化"变换。
# 实现统一放在 selection_algo（报告与每日优化共用同一份，禁止在此另写一份）。
hit_pick = SA.hit_pick


def _pois_cell_prob(m, score):
    """比分不在矩阵前 6 格时的兜底概率（独立泊松近似，单位 %）。"""
    try:
        h, a = (int(x) for x in str(score).split(':'))
    except (ValueError, AttributeError):
        return 0.0
    pmf = lambda k, lam: math.exp(-lam) * lam ** k / math.factorial(k)
    return round(pmf(h, m['lam_home']) * pmf(a, m['lam_away']) * 100, 1)


# 双档 = 模型排序第 2、第 3 可能比分（跳过头条）。实现同在 selection_algo。
hit_band = SA.band_scores


def quad_picks(m, k=2):
    """倾向象限内的概率前 k 个列出比分（仅内部/兼容用）。

    回测（score_rule_probe.py，1591 场生产口径）：
      Top1 15.4% → 双档 25.5% → Top3 32.2%。
    已被 hit_band() 取代：不约束象限的联合众数 Top1/Top2/Top3 = 16.6%/29.9%/39.9%，
    三项全部更高（象限约束会把跨象限的次优格，如主场场次里的 1:1，排掉）。
    """
    pr = m['prob']
    okey = max([('home',), ('draw',), ('away',)],
               key=lambda x: pr[x[0]])[0]
    q = lambda c: (c[0] > c[1]) if okey == 'home' else ((c[0] == c[1]) if okey == 'draw' else (c[0] < c[1]))
    out = []
    for t in m['top_scores']:
        try:
            h, a = (int(x) for x in str(t['score']).split(':'))
        except (ValueError, AttributeError):
            continue
        if q((h, a)):
            out.append((t['score'], t['prob']))
        if len(out) >= k:
            break
    return out


# 「量级参考比分」= λ 期望进球四舍五入（无偏口径，非押中口径）。实现同在 selection_algo。
expect_score = SA.expect_score


def score_cred(m):
    """比分可信度 = 按 λ 总量分档给出**实测命中率**（不是模型自评概率）。

    生产口径重测（2026-09-13，_grid_cache.json，4036 场 / w=0.3，联合众数口径）：
      λ≤2.0    → Top1 22.3% / Top2 34.5% / Top3 43.2% / ±1球 62.9%（n=229）
      2.0~2.3  → Top1 18.3% / Top2 30.8% / Top3 40.1% / ±1球 70.3%（n=377）
      2.3~2.6  → Top1 19.2% / Top2 32.8% / Top3 43.1% / ±1球 70.9%（n=717）
      2.6~3.0  → Top1 13.0% / Top2 23.8% / Top3 32.4% / ±1球 68.1%（n=1163）
      3.0~3.5  → Top1 13.4% / Top2 24.0% / Top3 33.4% / ±1球 66.3%（n=981）
      >3.5     → Top1 11.1% / Top2 22.7% / Top3 29.5% / ±1球 62.4%（n=569）
    语义：λ≤2.6（约 1/3 场次）单点命中 18~22%，是最值得看比分的区间；
    λ>2.6 之后单点稳定在 11~13%，且不再随 λ 单调下降 → 分档语义是「这段比分能不能照抄」，
    而不是命中率阶梯。高总进球场次请以方向与总量为主。
    （旧「λ≤2.3 单点 27.3%」为 1591 场小样本口径，已被 4036 场取代。）
    返回 (标签, class)。标签词表与方向/让球可信度统一：可用 / 慎用 / 别跟。
    """
    # 冷启动场次（任一侧无近期战绩）：λ 只能由「联赛基线 + 赔率反推」得到，
    # 与有战绩场次不可比，其单格概率常因 λ 悬殊而虚高 → 不作为「可照抄」看待。
    # （2026-09-14 实装：当日 007/014 两场冷启动占据了精选榜第 1、2 名）
    if m.get('cold') or (m.get('data_n') or {}).get('home', 1) == 0 \
            or (m.get('data_n') or {}).get('away', 1) == 0:
        return '数据不足', 'tag-red'
    lt = m['lam_home'] + m['lam_away']
    if lt <= 2.6:
        return '可用', 'tag-green'
    if lt <= 3.5:
        return '慎用', 'tag-yellow'
    return '别跟', 'tag-red'


def dir_cred(m):
    """方向可信度 = 按 1X2 三项中最高概率（方向确定性）分档。

    与 score_cred（比分口径，按 λ 总量分档）分工：
      score_cred → 「这个比分能不能照抄」（逐场卡片与比分精选榜用）
      dir_cred   → 「这个方向能不能跟」（4.1 胜负预测表用）

    分档：≥50% 可用（三率中最高者过半）／40%~50% 慎用（三者接近，方向无区分度）／<40% 别跟。
    冷启动场次也照常分档 —— 其方向概率由赔率反推（纯市场口径），方向判读依然有效；
    数据薄只影响「比分」侧（见 score_cred）。
    返回 (标签, class)。
    """
    pr = SA.prob1x2(m)
    top = max(pr.values()) if pr else 0
    if top >= 50:
        return '可用', 'tag-green'
    if top >= 40:
        return '慎用', 'tag-yellow'
    return '别跟', 'tag-red'


def rq_grade(prob, conf):
    """让球可信度分档（4.1 表与逐场卡片共用同一套词表）。

    V3.5 口径：按**选中项校准概率**分档，不再用 EV。
    校准概率≥50% 且不为低置信 → 可用；≥42% → 慎用；其余 → 别跟。
    （旧口径用 EV≥1.10 判「可用」，实盘 EV 越高命中反而越低，已废。）
    返回 (标签, class)。
    """
    p = float(prob)
    if p >= 50 and str(conf) != '低':
        return '可用', 'tag-green'
    if p >= 42:
        return '慎用', 'tag-yellow'
    return '别跟', 'tag-red'


def _rq_conf_of(hc):
    """回顾用：按 |让球| 复现当时置信度（1 高 / 2 中 / ≥3 低）。

    与 4.4 清单里的说明同一口径（|让球| 越深，模型对让球结果的区分度越差），
    回顾时快照只留了盘口没留置信度，用这条规则还原。
    """
    try:
        n = abs(int(float(hc)))
    except Exception:
        return '中'
    return '高' if n <= 1 else ('中' if n == 2 else '低')


def _rq_grade(p, conf):
    """回顾用让球可信度分档 → (词, tag 类, pct 类)。

    阈值与 rq_grade() 逐条一致：≥50% 且置信非低 可用 / ≥42% 慎用 / 其余别跟。
    """
    try:
        f = float(p)
    except Exception:
        return None
    if f <= 0:
        return None
    if f >= 50 and str(conf) != '低':
        return ('可用', 'tag-green', 'pct-hi')
    if f >= 42:
        return ('慎用', 'tag-yellow', 'pct-mid')
    return ('别跟', 'tag-red', 'pct-lo')


def _rq_tag(p, conf):
    """让球可信度词标（不带悬停），供 4.4 清单等窄列使用。"""
    g = _rq_grade(p, conf)
    return f'<span class="tag {g[1]}">{g[0]}</span>' if g else '<span class="tag tag-red">—</span>'


def _rq_cell(p, conf, pick='', odds=''):
    """让球可信度整格：只给结论词（可用 / 慎用 / 别跟）。

    当时概率、置信度、所选结果与赔率塞进 title —— 回顾表列多，
    词标 + 数值平铺会把这一行挤到换行。
    """
    g = _rq_grade(p, conf)
    if not g:
        return '<span class="tag tag-red">—</span>'
    tip = f'当时概率 {float(p):.1f}% · 置信{conf}'
    if pick:
        tip = f'{pick} · ' + tip
    if odds:
        tip += f' · 赔率 {odds}'
    return f'<span class="tag {g[1]}" title="{tip}">{g[0]}</span>'


def _rq_bucket(p, conf):
    """与 _rq_grade 同阈值的档位键，供让球回顾分档统计使用。"""
    g = _rq_grade(p, conf)
    return g[0] if g else None


_RQ_BUCKET_LAB = {'可用': '可用≥50%', '慎用': '慎用42~50%', '别跟': '别跟<42%'}


def _hc_show(hc):
    """让球盘口文案：正数主队受让、负数主队让球（4.1 主表与回顾共用）。"""
    try:
        v = int(float(hc))
    except Exception:
        return None
    lo = f'{v:+d}'
    if v == 0:
        return '平手', lo
    return (('受让 ' + lo[1:]) if v > 0 else ('让 ' + lo[1:])), lo


def _hc_cell(hc):
    """让球盘口整格：`让 1（-1）` / `受让 2（+2）`，括号内为带符号盘口。"""
    s = _hc_show(hc)
    if not s:
        return '<span style="color:var(--muted);">—</span>'
    show, lo = s
    return (f'{esc(show)}<span style="color:var(--muted);font-weight:400;'
            f'font-size:0.76rem;">（{esc(lo)}）</span>')


def rq_cells(m):
    """4.1 表的「让球盘口 + 让球可信度」两格（数据来自引擎 A 的让球盘偏差结论）。

    第二格给的是**可信度**（与「方向可信度」同一套词表）：这个让球盘能不能跟。
    价值方向与 EV 以小字附在标签后，便于回查依据。
    """
    rq = m.get('rq')
    if not rq:
        return ('<td style="text-align:center;color:var(--muted);">—</td>',
                '<td style="color:var(--muted);">无让球盘</td>')
    lo = str(rq['handicap'])
    b = rq['best']
    prob, conf = float(b['prob']), str(rq['conf'])
    txt, cls = rq_grade(prob, conf)
    return (f'<td style="text-align:center;white-space:nowrap;">{_hc_cell(lo)}</td>',
            f'<td style="white-space:nowrap;"><span class="tag {cls}">{txt}</span>'
            f' <span style="color:var(--muted);font-size:0.76rem;">'
            f'{esc(b["pick"])} · 概率 {prob:.0f}% · 置信{esc(conf)}</span></td>')


def lam_cred(lt):
    """比分区可信度 = 按该场 λ 总量分档（与逐场卡片同一口径）。

    词表与「方向可信度 / 让球可信度」统一为可用 / 慎用 / 别跟，
    语义 = 这段比分能不能照抄单点。
    """
    if lt is None:
        return '数据不足', 'tag-red'
    if lt <= 2.6:
        return '可用', 'tag-green'
    if lt <= 3.5:
        return '慎用', 'tag-yellow'
    return '别跟', 'tag-red'



# ---------- V3.3 二级盘：让球盘偏差 + 冷门风险 ----------
RQ_LABEL = {'W': '让球胜', 'D': '让球平', 'L': '让球负'}
UPSET_CLS = {'低': 'tag-green', '中': 'tag-yellow', '高': 'tag-red'}


def rq_block(m):
    """让球盘偏差提示卡：市场去水 → 纯模型 → 联合校准 → 最可能结果。

    V3.5 口径：给「校准概率最高的那注」，不追 EV（让球盘三选一抽水约 13%，
    长期两种口径都无正边际，但概率口径命中率高一档）。EV 仅作参考列展示。
    """
    rq = m.get('rq')
    if not rq:
        return ''
    b = rq['best']
    lo = rq['handicap']
    hcap_show = ('主队受让' + lo[1:] if lo.startswith('+')
                 else ('主队让' + lo[1:] if lo.startswith('-') else '平手'))
    ev_cls = 'var(--accent3)' if b['ev'] >= 1.10 else ('var(--accent2)' if b['ev'] >= 1.00 else 'var(--muted)')
    rows = ''
    for k in ('W', 'D', 'L'):
        rows += (f'<tr><td>{RQ_LABEL[k]}</td>'
                 f'<td style="font-family:monospace;">{esc(rq["odds"][k])}</td>'
                 f'<td>{rq["market"][k]:.1f}%</td>'
                 f'<td>{rq["model"][k]:.1f}%</td>'
                 f'<td><strong>{rq["calibrated"][k]:.1f}%</strong></td>'
                 f'<td style="font-family:monospace;color:{ev_cls};font-weight:700;">{rq["ev"][k]:.2f}</td></tr>')
    warn_html = ''
    if rq.get('warns'):
        warn_html = ('<br><span style="color:var(--accent3);">⚠️ ' +
                     '；'.join(esc(w) for w in rq['warns']) + ' —— 低置信，仅观察</span>')
    _gt, _gc = rq_grade(b['prob'], rq['conf'])
    return f'''
  <h4>让球盘偏差（{esc(hcap_show)} {esc(lo)} · |让球|={rq['abs']} · 最大分歧 {rq['div_pp']:.0f}pp · 置信度{rq['conf']}）</h4>
  <div class="table-wrap">
    <table class="history-table">
      <thead><tr><th>让球盘</th><th>赔率</th><th>市场去水</th><th>纯模型</th><th>联合校准</th><th>EV</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
  <p style="font-size:0.78rem;margin:0.3rem 0 0.7rem;">
    <b>最可能结果：</b><span class="tag {'tag-green' if b['prob'] >= 50 and rq['conf'] != '低' else ('tag-yellow' if b['prob'] >= 42 else 'tag-blue')}">{esc(b['pick'])} @{esc(b['odds'])}</span>
    校准概率 <strong>{b['prob']:.1f}%</strong>（EV {b['ev']:.2f}，仅参考不参与排序），
    模型−市场分歧 {rq['calibrated'][b['key']]-rq['market'][b['key']]:+.1f}pp。
    本场让球 <span class="tag {_gc}">{_gt}</span>。{warn_html}
  </p>
'''


def upset_block(m):
    """冷门风险提示：风险概率 + 影响因素分解。"""
    u = m.get('upset')
    if not u:
        return ''
    cls = UPSET_CLS.get(u['level'], 'tag-blue')
    extra = ''
    if u['level'] == '高':
        extra = ' <strong style="color:var(--accent3);">→ 不进入信心串关，仅可小注博冷</strong>'
    return (f'<div class="warning" style="border-left-color:var(--accent3);">'
            f'🎲 <b>冷门风险 {u["prob"]:.1f}%</b> '
            f'<span class="tag {cls}">{u["level"]}风险</span>{extra}<br>'
            f'<span style="font-size:0.8rem;">市场首选「{esc(u["market_top"])}」隐含 {u["market_top_prob"]:.1f}%'
            f'（历史同档翻车率均值 {u["base_rate"]:.1f}%）；'
            f'模型−市场分歧 {u["div_pp"]:+.1f}pp、|让球|{u["abs_handicap"]:g}、'
            f'λ和 {u["lam_sum"]:.2f}、市场熵 {u["entropy"]:.3f}。'
            f'时间外低风险 1/3 翻车 ≈25% / 高风险 ≈44%。</span></div>')


def upset_pct(m):
    u = m.get('upset')
    return u['prob'] if u else None


def upset_table():
    """4.4 冷门风险明细（按风险概率降序）。"""
    rows = [(upset_pct(m), m) for m in MATCHES if upset_pct(m) is not None]
    if not rows:
        return ''
    rows.sort(key=lambda x: -x[0])
    body = ''
    for p, m in rows:
        u = m['upset']
        cls = UPSET_CLS.get(u['level'], 'tag-blue')
        body += (f'<tr><td><span class="tag tag-blue">{esc(m["matchNumStr"])}</span></td>'
                 f'<td>{rank_tag(m["home"], m["home_rank"])}</td>'
                 f'<td>{rank_tag(m["away"], m["away_rank"])}</td>'
                 f'<td><span class="tag {cls}">{u["level"]}</span></td>'
                 f'<td style="font-family:monospace;font-weight:700;">{u["prob"]:.1f}%</td>'
                 f'<td>{esc(u["market_top"])} {u["market_top_prob"]:.1f}%</td>'
                 f'<td>{u["div_pp"]:+.1f}pp</td><td>{u["abs_handicap"]:g}</td>'
                 f'<td>{u["lam_sum"]:.2f}</td><td>{u["entropy"]:.3f}</td></tr>')
    return _sub_table(
        '4.5 冷门风险明细',
        f'冷门定义 = <b>市场首选方向未命中</b>（含平局）。训练基础率 <b>{rows[0][1]["upset"]["base_rate"]:.1f}%</b>。'
        '影响因素 = 市场首选概率、模型−市场分歧、|让球|、λ和、市场熵；'
        '时间外低风险 1/3 翻车 ≈25% / 高风险 ≈44%。'
        '<b>用法</b>：高风险场次不进信心串关（可小注博冷）；中风险场次少押单场方向。'
        '⚠️ 2026-09 样本较少，分层尚不显著，模型会随样本自动向基础率收缩。'
        '<br><b>信心评级</b>：星级 = <b>胜平负方向的确定性</b>（三率中最高者的概率），'
        '实测各档方向命中 <b>37.5% / 49.5% / 50.4% / 60.4% / 74.4%</b>（★ 越多越确定）。'
        '两者互补：上表<b>预测</b>风险，星级直接<b>读</b>方向确定性。',
        '<th>编号</th><th>主队</th><th>客队</th><th>风险</th><th>冷门概率</th><th>市场首选</th>'
        '<th>模型−市场</th><th>|让球|</th><th>λ和</th><th>市场熵</th>', body, fold=True)


BIG_CLS = {'高': 'tag-red', '中': 'tag-yellow', '低': 'tag-blue'}


def big_goals_table():
    """4.6 大比分（总进球 6+ / 7+）观察 —— 回答「哪场最像出大比分」。"""
    rows = [(m['big']['cal6'], m) for m in MATCHES if m.get('big')]
    if not rows:
        return ''
    rows.sort(key=lambda x: -x[0])
    body = ''
    for _p, m in rows:
        b = m['big']
        cls = BIG_CLS.get(b['level'], 'tag-blue')
        body += (f'<tr><td><span class="tag tag-blue">{esc(m["matchNumStr"])}</span></td>'
                 f'<td>{rank_tag(m["home"], m["home_rank"])}</td>'
                 f'<td>{rank_tag(m["away"], m["away_rank"])}</td>'
                 f'<td>{b["market6"]:.1f}%</td>'
                 f'<td><strong>{b["cal6"]:.1f}%</strong></td>'
                 f'<td>{b["cal7"]:.1f}%</td>'
                 f'<td>{b["cal6"] - b["cal7"]:.1f}%</td>'
                 f'<td style="font-family:monospace;">{b["odd6"]:g}</td>'
                 f'<td style="font-family:monospace;">{b["odd7"]:g}</td>'
                 f'<td style="font-family:monospace;">{b["ev7"]:.2f}</td>'
                 f'<td><span class="tag {cls}">{b["level"]}</span></td></tr>')
    top = rows[0][1]
    tb = top['big']
    p_any = (1 - math.prod(1 - m['big']['cal6'] / 100 for _p, m in rows)) * 100
    exp_n = sum(m['big']['cal6'] for _p, m in rows) / 100
    n_s = tb.get('n_samples') or 0
    return _sub_table(
        '4.6 大比分观察',
        f'口径：市场<b>总进球盘</b>去水后逐档校准（总进球盘的「6」与「7+」是两个独立档位，'
        f'6+ = 两者之和）。今日最像的一场：'
        f'<b>{esc(top["matchNumStr"])} {esc(top["home"])} vs {esc(top["away"])}</b>'
        f'（市场隐含 {tb["market6"]:.1f}% → 校准 {tb["cal6"]:.1f}%）；{len(rows)} 场里「至少一场 6+」≈'
        f'<b>{p_any:.0f}%</b>，期望 {exp_n:.2f} 场。'
        '<br>市场对高进球系统性定价偏高 —— 实测去水后 P(6+)、P(7+) 均值都明显高于实际，'
        '且概率越高偏离越大，故本表给出校准后的概率。'
        '<br><b>结论</b>：「最近天天有 6+」是<b>基础率 × 每天场次数</b>的必然，不是异象 —— '
        '每天 15 场时「至少一场 6+」本来就有 <b>62%</b>、30 场时 <b>88%</b>。'
        '直接按赔率买「恰好 6 球」「7+ 球」长期均为亏损。'
        '<b>所以本表只用于「哪场最像」，不构成投注建议</b>；要参与请只当小注娱乐。',
        '<th>编号</th><th>主队</th><th>客队</th><th>市场隐含P(6+)</th><th>校准P(6+)</th>'
        '<th>校准P(7+)</th><th>其中正好6球</th><th>6档赔率</th><th>7+档赔率</th>'
        '<th>校准EV(7+)</th><th>等级</th>', body, fold=True)


def market_dev_section(matches):
    """4.4 让球盘清单（按校准概率降序，V3.5 起不再按 EV 排）。"""
    rows = []
    for m in matches:
        rq = m.get('rq')
        if not rq:
            continue
        b = rq['best']
        rows.append((b['prob'], m, rq, b))
    if not rows:
        return ''
    rows.sort(key=lambda x: (-x[0], -x[2]['best']['ev']))
    body = ''
    for prob, m, rq, b in rows:
        cls = rq_grade(prob, rq['conf'])[1]
        up = upset_pct(m)
        up_str = f'{up:.0f}%' if up is not None else '-'
        body += (f'<tr><td><span class="tag tag-blue">{esc(m["matchNumStr"])}</span></td>'
                 f'<td>{rank_tag(m["home"], m["home_rank"])}</td>'
                 f'<td>{rank_tag(m["away"], m["away_rank"])}</td>'
                 f'<td>{esc(rq["handicap"])}</td>'
                 f'<td><span class="tag {cls}">{esc(b["pick"])}</span></td>'
                 f'<td style="font-family:monospace;">{esc(b["odds"])}</td>'
                 f'<td>{rq["market"][b["key"]]:.1f}%</td>'
                 f'<td>{rq["model"][b["key"]]:.1f}%</td>'
                 f'<td><strong>{rq["calibrated"][b["key"]]:.1f}%</strong></td>'
                 f'<td style="font-family:monospace;">{rq["ev"][b["key"]]:.2f}</td>'
                 f'<td>{rq["div_pp"]:.0f}pp</td>'
                 f'<td style="white-space:nowrap;">{_rq_tag(prob, rq["conf"])}</td>'
                 f'<td>{up_str}</td></tr>')
    return _sub_table(
        '4.4 让球盘偏差清单',
        '这一节给的是<b>让球盘上最可能的结果</b>（市场去水 + 纯模型联合校准后的最高概率），'
        '不是「赔率最划算的那注」。让球盘三选一抽水约 <b>13%</b>，'
        '按赔率追价值长期跑不赢水钱，因此排序只看概率、EV 仅作参考列。'
        '⚠️ <b>让球可信度</b> 列直接给结论：<b>校准概率≥50% 且置信≥中 可用</b>'
        '（≥42% 慎用，其余别跟）；|让球|=1 置信高、=2 中、≥3 低（样本不足，不建议跟）。'
        '<b>不要用它替换 1X2 判断</b>，也不要单独拿它做串关。',
        '<th>编号</th><th>主队</th><th>客队</th><th>让球</th><th>最可能结果</th><th>赔率</th>'
        '<th>市场</th><th>纯模型</th><th>联合校准</th><th>EV(参考)</th><th>最大分歧</th>'
        '<th>让球可信度</th><th>冷门风险</th>',
        body, fold=True)

def h2h_mean(m):
    hh = H2H.get(m['matchNumStr']) or []
    if not hh: return None
    return sum(x['home_goals']+x['away_goals'] for x in hh) / len(hh)

# ---------- 一、比赛总览 ----------
rows1 = ''
for m in MATCHES:
    pr = m['prob']
    best = max([('主胜', pr['home'], 'tag-green'), ('平局', pr['draw'], 'tag-yellow'), ('客胜', pr['away'], 'tag-red')], key=lambda x: x[1])
    tg = total_goals_info(m)
    o = m['odds']
    rows1 += (f'<tr><td><span class="tag tag-blue">{esc(m["matchNumStr"])}</span></td>'
              f'<td>{esc(m["league"])}</td>'
              f'<td>{rank_tag(m["home"], m["home_rank"])}</td>'
              f'<td style="text-align:center;color:var(--muted);">VS</td>'
              f'<td>{rank_tag(m["away"], m["away_rank"])}</td>'
              f'<td style="font-family:monospace;">{esc(o.get("胜","-"))}</td>'
              f'<td style="font-family:monospace;">{esc(o.get("平","-"))}</td>'
              f'<td style="font-family:monospace;">{esc(o.get("负","-"))}</td>'
              f'<td><span class="tag {best[2]}">{best[0]}</span></td>'
              f'<td><span class="tag {tg["cls"]}" title="λ总分{tg["lt"]:.2f}，≥3球{tg["ge3"]*100:.0f}%">{tg["tag"]} {tg["ge3"]*100:.0f}%</span></td></tr>')

overview_sec = f'''
<h2>一、比赛总览</h2>
<div class="card">
  <div class="table-wrap">
    <table>
      <thead><tr><th>编号</th><th>联赛</th><th>主队</th><th>VS</th><th>客队</th><th>胜赔</th><th>平赔</th><th>负赔</th><th>市场倾向</th><th>总进球倾向</th></tr></thead>
      <tbody>{rows1}</tbody>
    </table>
  </div>
</div>
'''

# ---------- 二、市场信心指数对比（模型胜平负概率） ----------
labels = json.dumps([m['matchNumStr'] for m in MATCHES], ensure_ascii=False)
ph = json.dumps([m['prob']['home'] for m in MATCHES])
pd_ = json.dumps([m['prob']['draw'] for m in MATCHES])
pa = json.dumps([m['prob']['away'] for m in MATCHES])

chart_sec = f'''
<h2>二、市场信心指数对比</h2>
<div class="card">
  <div id="confidenceChart" class="chart-container"></div>
</div>
<script src="https://cdn.jsdelivr.net/npm/echarts@5/dist/echarts.min.js"></script>
<script>
var chart = echarts.init(document.getElementById('confidenceChart'));
var matchLabels = {labels};
var homeWinProbs = {ph};
var drawProbs = {pd_};
var awayWinProbs = {pa};
chart.setOption({{
    title: {{ text: '模型V3.3胜平负概率分布', left: 'center', textStyle: {{ fontSize: 14 }} }},
  tooltip: {{ trigger: 'axis', axisPointer: {{ type: 'shadow' }} }},
  legend: {{ data: ['主胜概率', '平局概率', '客胜概率'], bottom: 0 }},
  grid: {{ left: '3%', right: '4%', bottom: '12%', containLabel: true }},
  xAxis: {{ type: 'category', data: matchLabels, axisLabel: {{ rotate: 45, fontSize: 10 }} }},
  yAxis: {{ type: 'value', name: '概率(%)', max: 80 }},
  series: [
    {{ name: '主胜概率', type: 'bar', stack: 'total', data: homeWinProbs, itemStyle: {{ color: '#2a9d8f' }} }},
    {{ name: '平局概率', type: 'bar', stack: 'total', data: drawProbs, itemStyle: {{ color: '#f4a261' }} }},
    {{ name: '客胜概率', type: 'bar', stack: 'total', data: awayWinProbs, itemStyle: {{ color: '#e63946' }} }}
  ]
}});
window.addEventListener('resize', function() {{ chart.resize(); }});
</script>
'''

# ---------- 三、逐场深度分析 ----------
TIER_CN = {'elite': '顶级豪门', 'strong': '传统劲旅', 'regular': '中坚力量', 'minnow': '底蕴薄弱'}


def pedigree_block(m):
    """球队历史底蕴对比表（展示层，不改概率）。欧冠/欧战场次突出欧战荣誉。"""
    h, a = m['home'], m['away']
    ph, pa = PED.get(h), PED.get(a)
    if not ph and not pa:
        return ''
    euro = m.get('league', '') in ('欧冠', '欧罗巴', '欧协联')
    ch, ca = COUNTRY.get(h, ''), COUNTRY.get(a, '')
    # 同一国家时把国名写进维度名；跨国对阵写在表头，避免一行塞两个国家
    cn = f'（{ch}）' if ch and ch == ca else ''
    dims = ([('欧冠冠军', 'ucl_titles'), ('近10季欧冠正赛', 'ucl_seasons_last10'),
             ('洲际冠军合计', 'cont_titles'), (f'本国联赛冠军{cn}', 'league_titles')] if euro
            else [('洲际冠军', 'cont_titles'), (f'本国联赛冠军{cn}', 'league_titles'),
                  (f'本国杯赛冠军{cn}', 'cup_titles')])

    def cell(p, key):
        if not p:
            return '<td style="color:var(--muted);">-</td>'
        v = p.get(key)
        return f'<td>{v if v is not None else "-"}</td>'

    rows = ''.join(f'<tr><td>{lb}</td>{cell(ph, k)}{cell(pa, k)}</tr>' for lb, k in dims)
    rows += (f'<tr><td>底蕴定位</td>'
             f'<td>{TIER_CN.get((ph or {}).get("tier", ""), "-")}</td>'
             f'<td>{TIER_CN.get((pa or {}).get("tier", ""), "-")}</td></tr>')
    notes = ' · '.join(x for x in [f'{h}：{ph.get("note")}' if ph and ph.get('note') else '',
                                   f'{a}：{pa.get("note")}' if pa and pa.get('note') else ''] if x)
    return f'''
  <h4>历史底蕴对比</h4>
  <div class="table-wrap">
    <table class="history-table">
      <thead><tr><th>荣誉维度</th><th>{esc(h)}{f'（{ch}）' if ch else ''}</th>
      <th>{esc(a)}{f'（{ca}）' if ca else ''}</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
  <p style="font-size:0.78rem;color:var(--muted);margin:0.3rem 0 0.7rem;">{esc(notes)}</p>
'''


# 引擎因素链的步骤名（顺序即推演顺序）。用于把 m['chain'] 字符串解析回结构化「因素 → λ」。
_CHAIN_STEPS = [
    ('基础λ', '① 近期战绩 EWMA'),
    ('xG融合', '② xG 融合'),
    ('无xG数据', '② xG（本场无数据）'),
    ('联赛收缩', '③ 联赛环境收缩'),
    ('H2H调整', '④ H2H 总量+方向'),
    ('市场混合', '⑤ 市场概率混合'),
    ('动态校准', '⑥ 动态校准'),
    ('零封修正', '⑦ 零封修正'),
    # 【2026-09-13 补齐】这三步此前不在链表里，导致「比分怎么推出来」缺最后一环：
    # 形状混合决定了最终比分矩阵的长什么样（w 长期与文档口径不符却没被发现，就是因为链里看不见）。
    ('比分形状混合', '⑧ 比分形状混合（联赛经验频率）'),
    ('Platt校准', '⑨ Platt 校准（平局修正）'),
    ('比分矩阵对齐发布1X2', '⑩ 比分矩阵对齐发布三率'),
]
_CHAIN_LAM_RE = re.compile(r'主([\d.]+)客([\d.]+)\s*$')


def chain_table(m):
    """【已停用 2026-10-22】逐场卡片的「比分是怎么推出来的（因素链）」表。

    用户要求报告不再展示比分推演过程，`match_card()` 已不再调用本函数；
    保留实现备离线排查用（`_CHAIN_STEPS` 仍被它引用）。
    
    引擎每一步都输出 (因素名, 说明, λ主, λ客)，report 里以字符串 chain 承载；
    这里解析回结构化，展示「因素 → λ」的推演过程，最后接到比分读法。
    """
    raw = (m.get('chain') or '').strip()
    if not raw:
        return ''
    by_name = {}
    for tok in raw.split(' → '):
        tok = tok.strip()
        mm = re.match(r'^([^(]+)\((.*)\)$', tok, re.S)
        if not mm:
            continue
        nm, inner = mm.group(1).strip(), mm.group(2)
        lm = _CHAIN_LAM_RE.search(inner)
        lam = None
        if lm:
            lam = (lm.group(1), lm.group(2))
            inner = inner[:lm.start()].rstrip(' ,')
        by_name.setdefault(nm, []).append((inner, lam))
    if not by_name:
        return ''
    hscore, hprob = head_score(m)
    out = ['<div class="table-wrap" style="margin-top:0.4rem;">',
           '<table class="history-table" style="font-size:0.8rem;">',
           '<thead><tr><th style="width:22%;">因素（推演顺序）</th>'
           '<th style="width:8%;">λ主</th><th style="width:8%;">λ客</th>'
           '<th class="cell-left">取值 / 说明</th></tr></thead><tbody>']
    last = None
    for nm, label in _CHAIN_STEPS:
        if nm not in by_name:
            continue
        inner, lam = by_name[nm][0]
        if lam is None:
            lam = last
        else:
            last = lam
        lam_cell = (f'{lam[0]}' if lam else '—'), (f'{lam[1]}' if lam else '—')
        info = inner if len(inner) <= 88 else inner[:86] + '…'
        out.append(f'<tr><td style="font-weight:600;">{esc(label)}</td>'
                   f'<td style="font-family:monospace;">{esc(lam_cell[0])}</td>'
                   f'<td style="font-family:monospace;">{esc(lam_cell[1])}</td>'
                   f'<td class="cell-left" style="color:var(--muted);font-size:0.76rem;">{esc(info)}</td></tr>')
    lh, la = m['lam_home'], m['lam_away']
    out.append(f'<tr style="background:rgba(52,122,252,0.08);">'
               f'<td style="font-weight:700;">＝ 发布 λ</td>'
               f'<td style="font-family:monospace;font-weight:700;">{lh:.2f}</td>'
               f'<td style="font-family:monospace;font-weight:700;">{la:.2f}</td>'
               f'<td class="cell-left" style="font-size:0.76rem;">两队期望进球 → 比分矩阵 → '
               f'<b>比分预测 {esc(dash(hscore))}</b></td></tr>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)


def _form_block(m, team, rows):
    """某队在本赛事的近期战绩小表（结果按该队视角：胜/平/负）。"""
    title = team
    if not rows:
        return (f'<div class="form-block"><div class="form-title">{esc(title)}</div>'
                f'<p class="form-empty">暂无记录</p></div>')
    trs = ''
    for r in rows:
        gf, ga = r['gf'], r['ga']
        cls = 'var(--win)' if gf > ga else ('var(--draw)' if gf == ga else 'var(--loss)')
        res = '胜' if gf > ga else ('平' if gf == ga else '负')
        h = f'<b>{esc(r["home"])}</b>' if r['home'] == team else esc(r['home'])
        a = f'<b>{esc(r["away"])}</b>' if r['away'] == team else esc(r['away'])
        trs += (f'<tr><td style="font-family:monospace;color:var(--muted);">{esc(str(r["date"])[5:])}</td>'
                f'<td class="cell-left">{h} vs {a}</td>'
                f'<td style="font-family:monospace;">{r["hg"]}-{r["ag"]}</td>'
                f'<td style="color:{cls};font-weight:700;">{res}</td></tr>')
    return (f'<div class="form-block"><div class="form-title">{esc(title)}</div>'
            f'<table class="history-table form-tbl"><thead><tr><th>日期</th><th>对阵</th>'
            f'<th>比分</th><th>结果</th></tr></thead><tbody>{trs}</tbody></table></div>')


def rank_table(m):
    """逐场卡：双方在本赛事积分榜中的位置（7M / 腾讯 / Fox 三源合一）。"""
    H = std_of(m['home'], m['league'])
    A = std_of(m['away'], m['league'])
    if not H and not A:
        return ''

    def rk(t):
        if not t:
            return '<td style="color:var(--muted);">-</td>'
        g = t.get('grp') or ''
        return f'<td><b>第 {t["rank"]}</b>' + (f'（{esc(_grp_name(g))}）' if g else '') + '</td>'

    def num(t, k, suf=''):
        if not t or t.get(k) is None:
            return '<td style="color:var(--muted);">-</td>'
        return f'<td>{t[k]}{suf}</td>'

    def wdl(t):
        if not t or not t.get('p'):
            return '<td style="color:var(--muted);">-</td>'
        return f'<td>{t["w"]}胜{t["d"]}平{t["l"]}负</td>'

    def gfa(t):
        if not t or t.get('gf') is None:
            return '<td style="color:var(--muted);">-</td>'
        gd = t.get('gd')
        extra = f'（净 {gd:+d}）' if isinstance(gd, int) else ''
        return f'<td>{t["gf"]}/{t["ga"]}{extra}</td>'

    rows = [('名次', rk(H), rk(A)),
            ('积分', num(H, 'pts', ' 分'), num(A, 'pts', ' 分')),
            ('场次', num(H, 'p'), num(A, 'p')),
            ('战绩', wdl(H), wdl(A))]
    if (H and H.get('gf') is not None) or (A and A.get('gf') is not None):
        rows.append(('进/失', gfa(H), gfa(A)))
    body = ''.join(f'<tr><td>{lb}</td>{ch}{ca}</tr>' for lb, ch, ca in rows)
    return (f'  <h4>积分排名 · {esc(m["league"])}</h4>\n'
            '  <div class="table-wrap"><table class="history-table rank-tbl">'
            f'<thead><tr><th>项目</th><th>{esc(m["home"])}</th><th>{esc(m["away"])}</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div>\n')


def _sub(html):
    """子板块统一加框：标题与内容同框，空块不落框。"""
    txt = (html or '').strip()
    return f'<div class="sub-box">{txt}</div>' if txt else ''


def _fold(label, hint, body, cls='', head_tag='h3', open_=False):
    """统一折叠区：原生 <details>，禁用 JS 也能展开；空内容不落块。

    标题放进 summary 且保留 h3 语义，目录脚本扫描得到它；点目录项时会自动
    展开所在的 details，因此折叠不会让右侧目录失效。
    open_=True 用于 4.1：常驻显示但仍套同一区块外壳，保证前日回顾落在区块内。
    """
    if not (body or '').strip():
        return ''
    tt = f'<h3>{label}</h3>' if head_tag == 'h3' else f'<b>{label}</b>'
    return (f'<details class="fold {cls}" data-fold{" open" if open_ else ""}>'
            f'<summary class="fold-sum"><span class="fold-ico">▸</span>{tt}'
            f'<span class="fold-hint">{esc(hint)}</span>'
            f'<span class="fold-cta"></span></summary>'
            f'<div class="fold-body">{body}</div></details>')


def match_card(m):
    hh = H2H.get(m['matchNumStr']) or []
    olabel, okey, dscore, dprob, oprob = direction_pick(m)
    tg = total_goals_info(m)
    # 比分区（头条 / 双档 / ±1球覆盖 / 概率组）由引擎 B（独立比分引擎）输出；
    # 引擎 B 不可用时回退到引擎 A 的矩阵口径，保证页面永远能出。
    _sp = score_pred(m)
    if _sp and _sp.get('top_scores'):
        _tsB = _sp['top_scores']
        hscore, hprob = _pub_head(m, _tsB)
        qp = [(t['score'], t['prob']) for t in _tsB if t['score'] != hscore][:2]
        bp = _sp['cover1'] / 100.0
        _lhB, _laB = _sp['lam_h'], _sp['lam_a']
        _grpB = ' · '.join(f'{dash(t["score"])} {t["prob"]:.1f}%' for t in _tsB[:7])
        _covB = f'Top3 {_sp["top3"]:.1f}% · 榜首 {_tsB[0]["prob"]:.1f}%'
    else:
        hscore, hprob = hit_pick(m)
        qp = hit_band(m, 2)
        bp = band_prob(m, hscore)
        _lhB, _laB = m['lam_home'], m['lam_away']
        _grpB = score_group(m, 5)
        _covB = f'Top3 {coverage(m,3):.1f}% · Top5 {coverage(m,5):.1f}%'
    escore, eprob, esame = expect_score(m)
    qp_join = ' + '.join(f'{dash(s)} {p:.1f}%' for s, p in qp) or dash(dscore)
    qp_plain = ' / '.join(dash(s) for s, _ in qp) or dash(dscore)
    qp_sum = sum(p for _, p in qp)
    hprob_str = f'｜模型给该比分 {hprob:.1f}%' if hprob is not None else ''
    # 联合众数落在倾向象限之外时（约 6 成场次会发生：P(主胜)>P(平) 但 P(1:1)>P(1:0)），
    # 加一句提示，避免读者以为报告自相矛盾 —— 概率高的是「方向」，命中率高的是「单格」。
    _hs_dir = ('home' if int(hscore.split(':')[0]) > int(hscore.split(':')[1])
               else ('draw' if int(hscore.split(':')[0]) == int(hscore.split(':')[1]) else 'away')
               ) if ':' in str(hscore) else okey
    hm_mark = ('' if _hs_dir == okey else
               f'<div class="pred-note">首选比分不在{olabel}方向内，双档已覆盖两者</div>')
    cred_tag, cred_cls = score_cred(m)
    # 注：不再展示「全局众数」（结构性退化为 1:1），改由 score_group / coverage 呈现
    hm = h2h_mean(m)
    hm_str = f'{hm:.2f} 球' if hm else '数据不足'
    factor_str = f'{m["h2h_factor"]:.2f}' + ('（含方向再分配）' if m['dir_applied'] else '')
    zero = m['zero']
    o = m['odds']
    hist_html = h2h_block(m, hh)
    # 双方本赛事近况与交锋并列展示（两者互补，不是二选一）
    lfh = LG_FORM.get((m['home'], m['league'])) or []
    lfa = LG_FORM.get((m['away'], m['league'])) or []
    form_html = ''
    if lfh or lfa:
        form_html = (f'<h4>近期战绩 · {esc(m["league"])}</h4>'
                     f'<div class="form-grid">{_form_block(m, m["home"], lfh)}'
                     f'{_form_block(m, m["away"], lfa)}</div>')
    # 冷门信号块
    sig_html = ''
    if m['signals'] and m['signals'] != ['无明显冷门信号']:
        sig_items = ''.join(f'<strong>{esc(s)}</strong>；' for s in m['signals'])
        sig_html = f'<div class="warning">⚠️ 冷门信号：{sig_items}</div>'
    _u = m.get('upset')
    upset_tag = (f' <span class="tag {UPSET_CLS.get(_u["level"], "tag-blue")}" '
                 f'style="margin-left:0.6rem;">冷门风险 {_u["prob"]:.0f}%（{_u["level"]}）</span>'
                 ) if _u else ''
    wx_html = weather_chip(m)
    _ko = kickoff_of(m.get('matchNumStr'))
    ko_html = f' <span class="kickoff">{esc(_ko)}</span>' if _ko else ''
    inj_html = injury_html(m)
    rank_html = rank_table(m)
    # 报告只给结构化名单，赛前分析（红彩短句与媒体段落）不再展示
    # 红彩补充块：数据对比 / 进球时段 / 裁判执法 / 盘路走势
    hc_stats = hc_stats_block(m)
    hc_goal = hc_goal_block(m)
    hc_ref = hc_ref_block(m)
    hc_dish = hc_dish_block(m)
    # 卡片默认只留「卡头+队名+赔率」与「比分与方向预测」两块，
    # 中间所有分析按原有顺序整体打包成一条折叠，顺序与内容都不变。
    _insight = (f'<div class="insight-grid">'
                f'<div class="insight-card"><div class="insight-label">H2H场均进球</div>'
                f'<div class="insight-value">{hm_str}</div></div>'
                f'<div class="insight-card"><div class="insight-label">H2H调整因子</div>'
                f'<div class="insight-value">{esc(factor_str)}</div></div></div>')
    intel_block = intel_html(m)
    _mid_parts = ([_sub(rank_html), _insight]
                  + [_sub(pedigree_block(m)), _sub(hist_html), _sub(form_html),
                     _sub(hc_stats), _sub(hc_goal), _sub(hc_ref), _sub(hc_dish),
                     _sub('<h4>伤停与缺阵</h4>' + inj_html)]
                  + ([_sub(intel_block)] if intel_block else [])
                  + [sig_html, upset_block(m), rq_block(m)])
    _n_mid = sum(1 for x in _mid_parts if (x or '').strip())
    mid_fold = _fold('展开本场完整分析',
                     f'{_n_mid} 项 · 积分排名 / 交锋 / 伤停 / 赛前情报 / 让球 / 冷门信号',
                     ''.join(_mid_parts), cls='fold-card', head_tag='b')
    return f'''
<div class="card" id="match-{esc(m["matchNumStr"])}">
  <div class="card-header">
    <span class="match-id">{esc(m["matchNumStr"])}</span>
    <span class="match-league">{esc(m["league"])}</span>
    <span class="match-time">{TODAY}</span>{ko_html}{wx_html}
  </div>

  <div class="match-teams">
    <span class="home">{team_with_rank(m["home"], m["home_rank"] or rank_of(m["home"], m["league"]), m["league"])}</span>
    <span class="vs">VS</span>
    <span class="away">{team_with_rank(m["away"], m["away_rank"] or rank_of(m["away"], m["league"]), m["league"])}</span>
  </div>

  <div class="odds-grid">
    <div class="odds-item"><div class="label">主胜</div><div class="value win">{esc(o.get("胜","-"))}</div></div>
    <div class="odds-item"><div class="label">平局</div><div class="value draw">{esc(o.get("平","-"))}</div></div>
    <div class="odds-item"><div class="label">客胜</div><div class="value loss">{esc(o.get("负","-"))}</div></div>
  </div>

{mid_fold}

  <div class="prediction">
    <div class="pred-title">🎯 比分与方向预测
      <span class="pred-dir">{olabel}倾向</span>
      <span class="tag {cred_cls}">可信度 {esc(cred_tag)}</span>{upset_tag}
    </div>
    <div class="pred-main">
      <span class="pred-item"><span class="pred-k">比分预测</span>
        <span class="pred-score">{dash(hscore)}</span></span>
      <span class="pred-item"><span class="pred-k">比分双档</span>
        <span class="pred-score sm">{esc(qp_plain)}</span></span>
      <span class="pred-item"><span class="pred-k">±1球覆盖</span>
        <span class="pred-v">{f'{bp*100:.1f}%' if bp is not None else '-'}</span></span>
      <span class="pred-item"><span class="pred-k">信心</span>{stars_html(m['stars'])}</span>
      <span class="pred-item"><span class="pred-k">总进球</span>
        <span class="pred-v">{tg['tag']} · 最可能 {tg['mode']} 球</span></span>
    </div>
    {hm_mark}
    {htft_card_row(m)}
    {('<div style="margin-top:0.35rem;font-size:0.76rem;color:var(--accent3);">'
      '⚠️ 本场竞彩未开出胜平负，<b>1X2 由比分盘反推</b>（31 档比分赔率去水后按主/平/客聚合）。</div>')
     if (m.get('odds') or {}).get('_hda_src') else ''}
  </div>
</div>
'''

deep_sec = '<h2>三、逐场深度分析</h2>\n' + '\n'.join(match_card(m) for m in MATCHES)

# ---------- 四、预测汇总（胜负+比分合并表 / 进球数）----------
DIR_TAG = {'主胜': 'tag-green', '平局': 'tag-yellow', '客胜': 'tag-red'}
rowsA = rowsB = rowsC = ''
for m in MATCHES:
    ts = m['top_scores']
    cold = esc(m['signals'][0]) if m['signals'] and m['signals'] != ['无明显冷门信号'] else '-'
    tg = total_goals_info(m)
    pr = m['prob']
    num_cell = f'<td><span class="tag tag-blue">{esc(m["matchNumStr"])}</span></td>'
    pair = f'<td>{rank_tag(m["home"], m["home_rank"])}</td><td>{rank_tag(m["away"], m["away_rank"])}</td>'
    # 4.1 胜负预测（引擎 A）：倾向 + 方向可信度 + 让球盘口与判读。比分区已拆到 4.2。
    dlabel2, dkey2, ds2, dp2, op2 = direction_pick(m)
    _cred_t, _cred_c = dir_cred(m)
    # 备选方向：三率第二高者，仅在「方向可信度」未达可用（最高率<50%）时并列给出。
    # 依据：9-08 起 599 场回测，最高率<45% 的场次首选 43%、首选+次选 73%（+30pp），
    # 45~50% 档 56%→82%；≥50% 场次首选已过半，无需第二选。
    _pr2 = SA.prob1x2(m)
    _ord2 = sorted(_pr2.items(), key=lambda kv: -float(kv[1] or 0))
    _alt_key = next((k for k, _ in _ord2 if k != dkey2), None)
    _ALT_CN = {'home': '主胜', 'draw': '平局', 'away': '客胜'}
    if _alt_key and op2 * 100 < 50:
        _alt_txt = _ALT_CN[_alt_key]
        _alt_cell = (f'<td><span class="tag {DIR_TAG.get(_alt_txt, "tag-blue")}">'
                     f'{_alt_txt} {float(_pr2[_alt_key] or 0):.1f}%</span></td>')
    else:
        _alt_cell = '<td style="text-align:center;color:var(--muted);">—</td>'
    _hc, _hj = rq_cells(m)
    _u = m.get('upset')
    _cold_cell = (f'<span class="tag {UPSET_CLS.get(_u["level"], "tag-blue")}">{_u["prob"]:.0f}%</span>'
                 if _u else '-')
    rowsA += (f'<tr>{num_cell}{pair}'
              f'<td><span class="tag {DIR_TAG.get(dlabel2, "tag-blue")}">{dlabel2} {op2*100:.1f}%</span></td>'
              f'<td><span class="tag {_cred_c}">{_cred_t}</span></td>'
              f'{_alt_cell}'
              f'{_hc}{_hj}'
              f'<td style="text-align:center;white-space:nowrap;">{_cold_cell}</td></tr>')
    # 4.2 比分预测（引擎 B：双方进球联合分布 —— 主/客各进几球 + 首选比分 + 双档比分）
    sp = score_pred(m)
    if sp and sp.get('top_scores'):
        _ts2 = sp['top_scores']
        _lt = sp['lam_h'] + sp['lam_a']
        _bct, _bcc = lam_cred(_lt)
        _pk2, _pkp2 = _pub_head(m, _ts2)
        _bd2 = [(t['score'], t['prob']) for t in _ts2 if t['score'] != _pk2][:2]
        _pp = (f' {_conf_tag(_pkp2)}' if _pkp2 is not None else '')
        _c1 = (f'<td style="font-family:monospace;white-space:nowrap;">'
               f'<b style="color:var(--accent);">{esc(_pk2)}</b>{_pp}</td>')
        if _bd2:
            _c2 = ('<td style="font-family:monospace;white-space:nowrap;">'
                   + ' + '.join(f'{esc(s)} {_conf_tag(p)}' for s, p in _bd2)
                   + '</td>')
        else:
            _c2 = '<td style="text-align:center;color:var(--muted);">—</td>'
        rowsC += (f'<tr>{num_cell}{pair}'
                  f'<td style="font-family:monospace;white-space:nowrap;">{sp["lam_h"]:.2f} / {sp["lam_a"]:.2f}</td>'
                  f'{_c1}{_c2}'
                  f'<td>{_conf_tag(sp["cover1"], 0)}</td>'
                  f'<td>{_conf_tag(sp["top3"], 0)}</td>'
                  f'<td><span class="tag {_bcc}">{_bct}</span></td></tr>')
    # 4.3 进球数预测（末列：半全场首选 + 双档覆盖 + 半场倾向）
    _hf = htft_info(m)
    if _hf:
        _warn = '（分散）' if _hf['cover2'] and _hf['cover2'] < HTFT_SCATTER else ''
        _dc = _hf['cond'].get('draw')
        _dtxt = ''
        if _dc:
            _dft = {'主胜': '主', '平局': '平', '客胜': '客'}.get(_dc['ft'], '')
            _dj = (_hf['cells'] or {}).get(f'平/{_dft}', 0.0)
            _dtxt = f' · 半场平则全场{_dft} {_dc["p"]:.0f}%（含前提 {_dj:.1f}%）'
        _sub = (f'<br><span style="color:var(--muted);">{_hf["cover2"]:.0f}% 双档{_warn}'
                f'{_dtxt}</span>') if _hf['cover2'] else ''
        _ht_cell = (f'<td style="white-space:nowrap;"><b>{esc(_hf["top"][0][0])}</b> '
                    f'{_conf_tag(_hf["p1"], 1, HTFT_HI, HTFT_MID)}{_sub}</td>')
    else:
        _ht_cell = '<td>—</td>'
    rowsB += (f'<tr>{num_cell}{pair}'
               f'<td><span class="tag {tg["cls"]}" title="λ总分{tg["lt"]:.2f}">{tg["tag"]}</span></td>'
               f'<td>{_conf_tag(tg["ge3"] * 100, 0)}</td>'
               f'<td>{_conf_tag(tg["ge4"] * 100, 0)}</td>'
               f'<td>{tg["mode"]} 球</td>'
               f'<td style="font-family:monospace;">{tg["lt"]:.2f}</td>'
               f'{_ht_cell}</tr>')

# 每个预测子板块下方挂一份前日回顾；占位符在报告装配末尾统一替换
_RECAP_MARK = {
    '4.1 胜负预测': '<!--RECAP_DIR-->',
    '4.2 比分预测': '<!--RECAP_SCORE-->',
    '4.3 进球数预测': '<!--RECAP_GOALS--><!--RECAP_HTFT-->',
    '4.4 让球盘偏差清单': '<!--RECAP_RQ-->',
    '4.5 冷门风险明细': '<!--RECAP_UPSET-->',
    '4.6 大比分观察': '<!--RECAP_BIG-->',
}


def _sub_table(title, note, head, body, fold=False, hint=''):
    inner = (f'<div class="card"><div class="table-wrap"><table>\n'
             f'  <thead><tr>{head}</tr></thead>\n  <tbody>{body}</tbody>\n'
             f'</table></div></div>\n'
             f'{_RECAP_MARK.get(title, "")}')
    if fold:
        return _fold(title, hint or f'{body.count("<tr")} 场明细 · 含前日回顾', inner)
    # 4.1 常驻显示，但套同一区块外壳（默认展开）：前日回顾落在区块内，
    # 与 4.2~4.6 一样沿用 .fold-body 内的嵌套样式，不再漂在表格卡片外。
    return _fold(title, hint or f'{body.count("<tr")} 场明细 · 含前日回顾', inner, open_=True)

summary4_sec = f'''
<h2>四、预测汇总</h2>
{_sub_table('4.1 胜负预测', '胜/平/负三率经校准；<b>倾向</b> = 三者中概率最高者。<b>方向可信度</b> = 只看方向能不能跟：三率中最高者 <b>≥50% 可用</b>、<b>40%~50% 慎用</b>（三者接近，方向缺乏区分度）、<b>&lt;40% 别跟</b>。<b>备选方向</b> = 三率第二高者，方向可信度未达「可用」（最高率 &lt;50%）时并列给出 —— 这类场次首选与次选合看明显高于只看首选。<b>让球盘</b> = 官方让球盘口（正数为主队受让）；<b>让球可信度</b> = 这个让球盘能不能跟，同样分 <b>可用 / 慎用 / 别跟</b>：<b>校准概率≥50% 且置信度≥中 可用</b>、<b>≥42% 慎用</b>、<b>其余别跟</b>（小字为最可能结果、概率与置信度）。',
'<th>编号</th><th>主队</th><th>客队</th><th>倾向</th><th>方向可信度</th><th>备选方向</th><th>让球盘</th><th>让球可信度</th><th>冷门</th>', rowsA)}
{_sub_table('4.2 比分预测', '按<b>双方进球数的联合分布</b>给出：<b>预期进球</b> = 两队各自的期望进球（左主右客）；<b>比分预测</b> = 首选比分（综合双方进球分布与比分盘定价选出的最优单格，同一比分每天最多出现 4 次以保证覆盖面，与逐场卡片一致，小字为该比分的概率）；<b>比分双档</b> = 除首选外概率最高的两个比分（小字为各自概率）。<b>可信度</b> = 这段比分能不能照抄单点：<b>可用 / 慎用 / 别跟</b>。单点长期约 <b>15%</b>，两格合计约 <b>20%</b>，<b>±1球覆盖</b>（实际比分落在可能比分1 上下各 1 球内）约 <b>67%</b> —— 跟比分先看这个。',
'<th>编号</th><th>主队</th><th>客队</th><th>预期进球(主/客)</th><th>比分预测</th><th>比分双档</th><th>±1球覆盖</th><th>Top3覆盖</th><th>可信度</th>', rowsC, fold=True) if rowsC else ''}
{_sub_table('4.3 进球数预测', 'λ主/客独立泊松相加。大球: P(≥3)≥58% · 小球: ≤42% · 其余均势；"最可能"为总进球众数。<b>半全场</b> = 半场/全场结果组合，给出最可能的组合、双档覆盖（首选+次选合计），以及「半场平」这个最常见分支之后的走向（半场平约占四成）。',
            '<th>编号</th><th>主队</th><th>客队</th><th>总进球倾向</th><th>P(≥3球)</th><th>P(≥4球)</th><th>最可能总进球</th><th>λ总分</th><th>半全场</th>', rowsB, fold=True)}
{market_dev_section(MATCHES)}
{upset_table()}
{big_goals_table()}
'''

# ---------- 六、核心策略与风险提示 ----------
by_stars = sorted(MATCHES, key=lambda m: (-m['stars'], -first_score(m)[1]))
conf_pool_all = [m for m in by_stars if m['stars'] >= 3]
# V3.3：高冷门风险场次不进信心串关（时间外高风险 1/3 翻车率 ≈44% vs 低风险 ≈25%）
_hi_risk = [m for m in conf_pool_all if (m.get('upset') or {}).get('level') == '高']
conf_pool = [m for m in conf_pool_all if m not in _hi_risk]
cold_pool = [m for m in MATCHES if any(('凯利' in s or '排名背离' in s or '爆冷' in s or '防平防冷' in s or '双平' in s) for s in m['signals'])]

def make_group(ms):
    """比分串关的腿：统一走头条口径「命中比分」（矩阵联合众数），概率取该比分模型概率。

    此处只作高赔彩票型展示：lambda_level_probe.py 回测 3 串 1（比分腿）198 天仅中 1 天（0.5%），
    故真实概率必须如实标注，不作推荐强度使用。
    """
    legs, odds_prod, prob_prod = [], 1.0, 1.0
    for m in ms:
        _ol, _ok, ds, dp, _op = direction_pick(m)
        s, hp = head_score(m)
        p = (hp / 100.0) if hp is not None else dp
        odd = score_odd(m, s)
        legs.append(f"[{m['matchNumStr']}]{m['home']}vs{m['away']} {dash(s)}")
        if odd:
            try: odds_prod *= float(odd)
            except ValueError: pass
        prob_prod *= p
    return ' × '.join(legs), odds_prod, prob_prod

# 比分串关推荐：信心串关（多组）+ 冷门串关（多组）
# 组数/腿数随当日场次缩放：每组至少2组、每组至少2腿
N = len(MATCHES)
legs_per_group = 3 if N >= 15 else 2
n_conf_groups = min(3, max(2, N // 8))     # 24场→3组，16场→2组，8场以下→2组
n_cold_groups = min(3, max(2, N // 10))    # 30场→3组，24场→2组，20场以下→2组
GROUP_NAME = ['A', 'B', 'C', 'D']

# 信心池不足时按冷门风险升序回补高冷门场次（保证组数，并在文案中显式说明）
_need_conf = n_conf_groups * legs_per_group
_conf_backfill = []
if len(conf_pool) < _need_conf:
    _pool = sorted(_hi_risk, key=lambda m: upset_pct(m) or 0)
    _conf_backfill = _pool[:_need_conf - len(conf_pool)]
    conf_pool = conf_pool + _conf_backfill

parlays = []
for i in range(n_conf_groups):
    legs = conf_pool[i*legs_per_group:(i+1)*legs_per_group]
    if len(legs) < 2:
        break
    parlays.append(('信心', GROUP_NAME[i], make_group(legs), min(m['stars'] for m in legs),
                    f"{len(legs)}串1：取评级最高（4-5★优先）的{len(legs)}场，比分腿用模型首选比分"
                    + ("；已剔除高冷门风险场次" if _hi_risk and not _conf_backfill else "")))

cold_sorted = sorted(cold_pool, key=lambda m: (-len(m['signals']), -first_score(m)[1]))
need = n_cold_groups * legs_per_group
if len(cold_sorted) < need:  # 冷门池不足：用信心池剩余场次锚定补足
    cold_sorted += [m for m in conf_pool if m not in cold_sorted][:need - len(cold_sorted)]
for i in range(n_cold_groups):
    legs = cold_sorted[i*legs_per_group:(i+1)*legs_per_group]
    if len(legs) < 2:
        break
    parlays.append(('冷门', GROUP_NAME[i], make_group(legs), min(m['stars'] for m in legs),
                    f"{len(legs)}串1：凯利异常/排名背离/德比双平等博平博冷方向，小注博高赔"))

parlay_rows = ''
for typ, gname, (comb, op, pp), st, note in parlays:
    cls = 'parlay-confident' if typ == '信心' else 'parlay-upset'
    parlay_rows += (f'<tr class="{cls}"><td class="cell-left"><strong>{typ}串关 {gname}</strong><br>'
                    f'<span style="font-size:0.72rem;color:var(--muted);">{esc(note)}</span></td>'
                    f'<td class="cell-left">{esc(comb)}</td>'
                    f'<td style="font-family:monospace;font-weight:700;">{op:.2f}</td>'
                    f'<td>{pp*100:.2f}%</td><td>{stars_html(st)}</td></tr>')

# ---------- 方向串关（主口径，2026-09-13 新增）----------
# 依据 lambda_level_probe.py（1591 场，198 个比赛日）：以「倾向」为腿的 3 串 1 全中 25.3%、
# ROI −3.0%；而以「方向首选比分」为腿的 3 串 1 全中仅 0.5%（198 天中 1 天）。
DIR_ODD_KEY = {'home': '胜', 'draw': '平', 'away': '负'}


def make_dir_group(ms):
    legs, odds_prod, prob_prod = [], 1.0, 1.0
    for m in ms:
        olabel, okey, _ds, _dp, op = direction_pick(m)
        od = (m.get('odds') or {}).get(DIR_ODD_KEY.get(okey, '胜')) or ''
        legs.append(f"[{m['matchNumStr']}]{m['home']}vs{m['away']} {olabel}")
        if od:
            try:
                odds_prod *= float(od)
            except ValueError:
                pass
        prob_prod *= op
    return ' × '.join(legs), odds_prod, prob_prod


parlay_dir_rows = ''
for i in range(n_conf_groups):
    _legs = conf_pool[i*legs_per_group:(i+1)*legs_per_group]
    if len(_legs) < 2:
        break
    _comb, _op, _pp = make_dir_group(_legs)
    _st = min(m['stars'] for m in _legs)
    parlay_dir_rows += (f'<tr class="parlay-confident"><td class="cell-left"><strong>方向串关 {GROUP_NAME[i]}</strong><br>'
                        f'<span style="font-size:0.72rem;color:var(--muted);">'
                        f'{len(_legs)}串1：评级最高（4-5★优先）的{len(_legs)}场，只取「倾向」不押比分'
                        + ("；已剔除高冷门风险场次" if _hi_risk and not _conf_backfill else "") + '</span></td>'
                        f'<td class="cell-left">{esc(_comb)}</td>'
                        f'<td style="font-family:monospace;font-weight:700;">{_op:.2f}</td>'
                        f'<td>{_pp*100:.1f}%</td><td>{stars_html(_st)}</td></tr>')

stars_dist = Counter(m['stars'] for m in MATCHES)
top_star = max(stars_dist) if stars_dist else 0
dist_desc = ' / '.join(f"{stars_dist.get(s,0)}场{s}★" for s in (5, 4, 3, 2, 1) if stars_dist.get(s, 0))
hi_note = '无4★以上场次——' if top_star < 4 else (f"共{stars_dist.get(4,0)+stars_dist.get(5,0)}场高信心场次，" if top_star >= 4 else '')
cold_cnt = sum(1 for m in MATCHES if m['signals'] != ['无明显冷门信号'])
dir_cnt = sum(1 for m in MATCHES if m['dir_applied'])
lam_mean = sum(m['lam_total'] for m in MATCHES) / len(MATCHES)
_lvl = Counter((m.get('upset') or {}).get('level') for m in MATCHES if m.get('upset'))
_upsets = [m['upset']['prob'] for m in MATCHES if m.get('upset')]
_upset_mean = sum(_upsets) / len(_upsets) if _upsets else 0
_rq_val = [m for m in MATCHES if m.get('rq') and m['rq']['best']['prob'] >= 50
           and m['rq']['conf'] in ('高', '中')]
_rq_void = [m for m in MATCHES if m.get('rq') and m['rq']['best']['prob'] >= 50
            and m['rq']['conf'] == '低']
_rq_hit = '、'.join(f"{m['matchNumStr']} {m['rq']['best']['pick']}({m['rq']['best']['prob']:.0f}%)"
                    for m in sorted(_rq_val, key=lambda x: -x['rq']['best']['prob'])[:4])
_bigs = sorted([m for m in MATCHES if m.get('big')], key=lambda m: -m['big']['cal6'])
_big_top = _bigs[0] if _bigs else None
_big_any = (1 - math.prod(1 - m['big']['cal6'] / 100 for m in _bigs)) * 100 if _bigs else 0
# 以下 9 项策略自检指标 11-08 起只作内部记录，不再渲染到公开报告。
# 内容属模型自检 / 口径 / 方法论说明，公开页重复逐场信息且暴露内部参数。
_big_line = ''
if _big_top:
    _bt = _big_top['big']
    _big_line = (
        f'今日最像出 6+ 的一场：{_big_top["matchNumStr"]} '
        f'{_big_top["home"]}vs{_big_top["away"]}'
        f'（校准 P(6+)≈{_bt["cal6"]:.1f}%，市场隐含 {_bt["market6"]:.1f}%）；'
        f'{len(_bigs)} 场「至少一场 6+」≈ {_big_any:.0f}%。'
        '市场对高进球系统性定价偏高，按赔率买「6 球」与「7+」长期均亏损；'
        '「最近天天有大球」是基础率 × 场次数的必然，不是可押的规律。')

# ---------- 内部记录：策略自检指标（不进公开报告，也不推 gh-pages） ----------
try:
    _idir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_internal_strategy')
    os.makedirs(_idir, exist_ok=True)
    _ilines = [
        f'# {TODAY} 策略自检（内部记录，不进公开报告）', '',
        f'- 评级分布：{dist_desc}；最高 {top_star}★；信心池 {len(conf_pool_all)} 场，剔除高冷门风险 {len(_hi_risk)} 场，不足时回补 {len(_conf_backfill)} 场',
        f'- 冷门信号场次：{cold_cnt}（凯利指数异常 / 排名与赔率背离 / 防平防冷等）',
        f'- 场均总进球 λ：{lam_mean:.2f}；H2H 大球因子≥1.3x 偏大球，H2H 偏低偏闷平',
        f'- 平均冷门概率：{_upset_mean:.1f}%；低/中/高风险 {_lvl.get("低",0)}/{_lvl.get("中",0)}/{_lvl.get("高",0)} 场；高风险 1/3 翻车率≈44% vs 低风险≈25%',
        f'- 大比分观察：{_big_line or "无"}',
        f'- 让球盘：概率≥50% 且置信度≥中 {len(_rq_val)} 场（{_rq_hit or "无"}）；概率达标但置信度低、判不可跟 {len(_rq_void)} 场。让球盘抽水约 13%，按概率给方向、不按赔率追价值',
        f'- H2H 方向性调整：{dir_cnt} 场',
        '- 伤病：多支球队伤病与战意已纳入逐场分析，核心球员缺阵影响强队战力',
        '- 凯利指数：模型与市场方向背离的场次已在冷门列标注',
        f'- 串关：方向 {parlay_dir_rows.count("<tr class=")} 组 / 比分 {parlay_rows.count("<tr class=")} 组，每组 {legs_per_group} 腿；比分串关仅彩票型展示（3 腿全中率 <1%）',
    ]
    with open(os.path.join(_idir, f'{TODAY}.md'), 'w', encoding='utf-8') as _f:
        _f.write('\n'.join(_ilines) + '\n')
except Exception:
    pass

if not parlay_dir_rows.strip():
    parlay_dir_rows = ('<tr><td colspan="5" style="color:var(--muted);font-size:0.8rem;'
                       'padding:0.6rem 0.5rem;">当日可串场次不足，未生成方向串关组合。</td></tr>')
if not parlay_rows.strip():
    parlay_rows = ('<tr><td colspan="5" style="color:var(--muted);font-size:0.8rem;'
                   'padding:0.6rem 0.5rem;">当日可串场次不足，未生成比分串关组合。</td></tr>')

strategy_sec = f'''
<h2>六、串关推荐</h2>
<div class="parlay-section">
  <h3>方向串关推荐</h3>
  <table class="parlay-table">
    <tr><th>类型</th><th>组合</th><th>组合赔率</th><th>综合概率</th><th>信心评级</th></tr>
    {parlay_dir_rows}
  </table>
  <div class="parlay-note">注：以「倾向」（胜/平/负）为串关腿，不押具体比分。长期回测单腿方向命中约 54%、3 腿全中约 25%，是唯一接近盈亏平衡的串关口径（比分串关全中率不到 1%，仅供博高赔）。</div>
</div>

<div class="parlay-section">
  <h3>比分串关推荐</h3>
  <table class="parlay-table">
    <tr><th>类型</th><th>组合</th><th>组合赔率</th><th>综合概率</th><th>信心评级</th></tr>
    {parlay_rows}
  </table>
  <div class="parlay-note">注：综合概率为各场比分腿概率连乘。<b>比分串关 3 腿全中率不到 1%</b>，组合概率常低至 0.1%~0.4%——请当买彩票而非投资建议，切勿重注。想提高命中率请看上表 <b>Top3 覆盖 / ±1球覆盖</b>，而非串关。信心串关绿色背景，冷门串关橙色背景（博平/博冷高赔方向）；组数与腿数随当日场次数量调整。</div>
</div>

<!--RECAP_PARLAY-->
'''

# ---------- 📊 动态校准与历史命中率 ----------
cal_daily = ''.join(
    f'<div class="cal-item"><span>{d["date"]}（{d["n"]}场）</span>'
    f'<span>预测均值 <strong>{d["pred"]:.2f}</strong> | 实际均值 <strong>{d["actual"]:.2f}</strong> | 偏差比 <strong>{d["actual"]/d["pred"]:.2f}</strong></span></div>'
    for d in CALIB.get('daily', []))
calib_sec = f'''
<h2>📊 动态校准与历史命中率</h2>
<div class="calibration-box">
  <div class="cal-item">
    <span>近5期预测总进球均值</span>
    <span><strong>{CALIB['pred_mean']:.2f}球</strong> | 实际均值: <strong>{CALIB['actual_mean']:.2f}球</strong></span>
  </div>
  <div class="cal-item">
    <span>系统偏差比</span>
    <span><strong style="color:var(--accent3);">{CALIB['ratio']:.2f}</strong> → 模型系统性低估 → λ×<strong>{CALIB['factor']:.2f}</strong> 已应用</span>
  </div>
  <div class="cal-item">
    <span>H2H 方向性再分配</span>
    <span><strong style="color:var(--accent2);">{dir_cnt}</strong> 场应用总量守恒再分配，胜负记录直接参与λ分配</span>
  </div>
  <div class="cal-item">
    <span>零封修正效果</span>
    <span>零封频率≤15%→P(0)×0.6，16-25%→×0.8，26-40%→×1.0，&gt;40%→×1.2，逐场已应用</span>
  </div>
  {cal_daily}
</div>
'''

now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
league_sec = build_league_sec(MATCHES)


def _fold_league_cards(sec):
    """第五节：h2 常驻，正文按联赛/杯赛逐个折叠（不再整节一个大折叠）。

    用 div 栈切出每张 <div class="league-card"> 的完整内容，卡片内首个
    <h4>（联赛名 + 赛季/轮次）上移为折叠头并删掉，避免展开后重复标题。
    榜单渲染器完全不动，表格数据原样保留。
    """
    import re as _re
    cut = sec.find('</h2>')
    if cut < 0:
        return sec
    head, body = sec[:cut + 5], sec[cut + 5:]
    # 联赛折叠条与 4.x 折叠条同层同宽：去掉多余的 league-overview-grid 包裹，
    # 否则这层容器会带来额外边距，宽度与上面的折叠条对不齐。
    body = body.replace('<div class="league-overview-grid">', '', 1).rstrip()
    if body.endswith('</div>'):
        body = body[:-len('</div>')]
    tag = '<div class="league-card">'
    out, pos, last = [head], 0, 0
    while True:
        a = body.find(tag, pos)
        if a < 0:
            break
        out.append(body[last:a])
        b = a + len(tag)
        depth, end = 1, None
        for m in _re.finditer(r'<div\b|</div>', body[b:]):
            depth += 1 if m.group(0).startswith('<div') else -1
            if depth == 0:
                end = b + m.start()
                break
        if end is None:
            return sec          # 结构异常则原样返回，不冒险截断页面
        inner = body[b:end]
        h4a = inner.find('<h4')
        label = ''
        if h4a >= 0:
            h4b = inner.find('</h4>', h4a)
            if h4b > 0:
                label = inner[inner.find('>', h4a) + 1:h4b].strip()
                inner = inner[:h4a] + inner[h4b + 5:]
        if label:
            out.append(_fold(label, '', inner.strip(),
                             cls='fold-league', head_tag='b'))
        else:
            out.append(f'{tag}{inner}</div>')
        last = end + len('</div>')
        pos = last
    out.append(body[last:])
    return '\n'.join(out)


league_sec = _fold_league_cards(league_sec)

# ---------- 🎯 今日比分精选（该押哪几场） ----------
# 依据（_daily_top_probe.py，4036 场 / 241 个比赛日，生产口径 w=0.3）：
#   全场次单比分命中 14.94%；按「模型给该比分的概率」排序每日取前 k 场 →
#   前1场 21.16%、前2场 21.88%、前3场 20.50%、前5场 19.64%；取前3场时 49.0% 的比赛日至少中 1 场。
#   模型自评概率五等分档实测命中单调：10.8% → 12.2% → 14.1% → 17.6% → 20.0%（最强档是最弱档的 1.9 倍）。
#   等价排序器（差 ≤1.4pp，均在噪声内）：λ总量最低 21.58/21.46/20.78%；概率÷λ总量 20.75/20.83/20.78%。
#   预测本身不改动，本节只是把「模型自己最有把握的场次」挑出来。
# ---------- 双档数量 & 准确率策略（用户 2026-09-16 定调）----------
# 每档：比分精选 TIER_PK 场、大胆档 TIER_BD 场（第一档）。
# 档数规则（用户定调）：以 N_TIER_BASE 场为基准 1 档，每多 N_TIER_STEP 场加 1 档
#   （10场→1档、18场→2档、26场→3档…）；每档场数固定，故总量成倍数增加。
# 优先保证第一档准确率——所有场次按「质量」从高到低排序，第一档取质量最高的
#   前 TIER_PK/TIER_BD 场，其后每档取次优的增量场次。
# 两个档完全独立计算：比分精选按「命中比分概率 × λ 质量系数」，
# 大胆档按「进攻型参考比分（量级档/极限档）模型概率」。
# 每日复盘后由 _optimize_selection.py 刷新 selection_tuning.json（质量系数 / 降权 / 门槛），
# 报告读取该文件以持续提升准确率；缺失则用下方内联默认。
TIER_PK = SA.TIER_PK        # 比分精选每档场数
TIER_BD = SA.TIER_BD        # 大胆档每档场数
N_TIER_BASE = SA.N_TIER_BASE   # 基准：10 场 → 1 档
N_TIER_STEP = SA.N_TIER_STEP   # 每多 8 场 → 多 1 档（18场→2档、26场→3档、34场→4档…）
TIER_MAX = SA.TIER_MAX      # 档数上限（安全护栏；切片不足时该档自然不出现）


def _selection_tuning():
    return SA.load_tuning()


_TUNING = _selection_tuning()


def _pk_ref(m):
    """比分精选自带模型：本板块自己算分布，自己出头条与双档（不读引擎比分矩阵）。"""
    return SA.pk_ref(m, _TUNING)


def _lambda_quality(lt):
    return SA.lambda_quality(lt, _TUNING)


# 两块独立成榜（唯一入口 SA.split_boards）：比分精选先占位，大胆档只在剩余场次中独立选取。
# 排序、分档、冷启动排除、互斥全部由 selection_algo 负责，本文件不再自写排序。
_pk_t, _pk_flat, _bd_t, _bd_flat, _cold_matches = SA.split_boards(MATCHES, _TUNING)
_pk_tier_list = [[k + (m,) for k, m in t] for t in _pk_t]
_bd_tier_list = [[k + (m,) for k, m in t] for t in _bd_t]
# 档内展示顺序 = 比赛编号（不再用行序号列；分档仍按把握度，第一档就是把握度最高的那批）
for _t in _pk_tier_list:
    _t.sort(key=lambda x: _numkey(x[-1]))
for _t in _bd_tier_list:
    _t.sort(key=lambda x: _numkey(x[-1]))
_picks = [x for t in _pk_tier_list for x in t]
_bold = [x for t in _bd_tier_list for x in t]
_cold_list = [m.get('matchNumStr') or m.get('id') for m in _cold_matches]
_cold_note = ('注：' + '、'.join(esc(x) for x in _cold_list)
              + ' 缺少近期战绩，把握度与其他场次不可比，未纳入本榜。') if _cold_list else ''
_rows_pk = ''
_i = 0
for _ti, _tier in enumerate(_pk_tier_list, 1):
    if _ti >= 2:
        _rows_pk += (f'<tr><td colspan="8" style="background:rgba(128,128,128,0.10);'
                     f'font-size:0.74rem;font-weight:700;color:var(--muted);'
                     f'padding:0.35rem 0.5rem;">第{_ti}档（其余高置信场次 · 增量）</td></tr>')
    for (_s, _pf, _lt, _cf, _m) in _tier:
        _i += 1
        # 双档取本板块自己分布的第 2/3 高（不再引用引擎比分矩阵）
        _b2 = [(x[0], x[1]) for x in _pk_ref(_m)[2]]
        _b2txt = ' + '.join(dash(x[0]) for x in _b2) or dash(_s)
        _bb = band_prob(_m, _s)
        _ct, _cc = score_cred(_m)
        _rows_pk += (
            f'<tr>'
            f'<td><span class="tag tag-blue">{esc(_m["matchNumStr"])}</span> {esc(_m["league"])}</td>'
            f'<td>{esc(_m["home"])} vs {esc(_m["away"])}</td>'
            f'<td style="font-family:monospace;font-weight:700;color:var(--accent);">{dash(_s)}</td>'
            f'<td style="font-family:monospace;font-size:0.8rem;">{esc(_b2txt)}</td>'
            f'<td style="font-family:monospace;">{(f"{_bb*100:.0f}%" if _bb is not None else "-")}</td>'
            f'<td style="font-family:monospace;">{_pf:.1f}%</td>'
            f'<td style="font-family:monospace;">{_lt:.2f}</td>'
            f'<td><span class="tag {_cc}">{esc(_ct.split("（")[0])}</span></td></tr>')

picks_sec = f'''
<h2>🎯 今日比分精选</h2>
<div class="card">
  <div class="table-wrap">
    <table class="pick-tbl">
      <thead><tr><th>编号 · 联赛</th><th>对阵</th><th>命中比分</th><th>双档</th>
      <th>±1球</th><th>模型概率</th><th>λ总</th><th>可信度</th></tr></thead>
      <tbody>{_rows_pk}</tbody>
    </table>
  </div>
<!--RECAP_PICKS-->
</div>
'''

# ---------- 🔥 大胆档（自带模型 · 进攻型参考） ----------
# 本档是独立板块：只用引擎 λ 自建比分分布，不看引擎的比分矩阵，也不与比分精选共享口径。
# 候选池在比分精选占位后互斥选取（同一场次不会两榜都上）。
#   量级档 = 该场倾向象限内、总球数按自身模型上移一档的最高概率比分；
#   极限档 = 同象限、总球数再上一档的最高概率比分。实现统一在 selection_algo.bd_ref。
def _bold_ref(m):
    return SA.bd_ref(m, _TUNING)


def _bold_rank(m):
    """排序（独立计算）：只看本档两个参考比分自身的模型概率，总 λ 仅作次级排序。

    实现统一放在 selection_algo，报告与每日优化共用同一份。"""
    return SA.bd_tuple(m, _TUNING)


_rows_bd = ''
_i = 0
for _ti, _tier in enumerate(_bd_tier_list, 1):
    if _ti >= 2:
        _rows_bd += (f'<tr><td colspan="6" style="background:rgba(128,128,128,0.10);'
                     f'font-size:0.74rem;font-weight:700;color:var(--muted);'
                     f'padding:0.35rem 0.5rem;">第{_ti}档（其余进攻型参考场次 · 增量）</td></tr>')
    for (_bp, _lt, _m) in _tier:
        _i += 1
        _s, _sp = head_score(_m)
        _e, _ep, _x, _xp = _bold_ref(_m)
        # 注：Python 3.11 的 f-string 表达式内禁止反斜杠，故把带引号的 <span> 前缀先拼好
        _ep_txt = (" " + _conf_tag(_ep)) if _ep is not None else ""
        _xp_txt = (" " + _conf_tag(_xp)) if _xp is not None else ""
        _rows_bd += (
            f'<tr>'
            f'<td><span class="tag tag-blue">{esc(_m["matchNumStr"])}</span> {esc(_m["league"])}</td>'
            f'<td>{esc(_m["home"])} vs {esc(_m["away"])}</td>'
            f'<td style="font-family:monospace;color:var(--muted);">{dash(_s)}</td>'
            f'<td style="font-family:monospace;font-weight:700;color:var(--accent3);">{dash(_e)}'
            f'{_ep_txt}</td>'
            f'<td style="font-family:monospace;font-weight:700;color:var(--accent);">{dash(_x) if _x else "—"}'
            f'{_xp_txt}</td>'
            f'<td style="font-family:monospace;">{_lt:.2f}</td></tr>')

if not _rows_bd.strip():
    _rows_bd = ('<tr><td colspan="6" style="color:var(--muted);font-size:0.8rem;'
                'padding:0.6rem 0.5rem;">当日无可选进攻型参考场次（场次偏少或均属冷启动）。</td></tr>')

bold_sec = f'''
<h2>🔥 大胆档</h2>
<div class="card">
  <div class="table-wrap">
    <table class="pick-tbl bold-tbl">
      <thead><tr><th>编号 · 联赛</th><th>对阵</th><th>稳档（头条）</th>
      <th>量级档</th><th>极限档</th><th>λ总</th></tr></thead>
      <tbody>{_rows_bd}</tbody>
    </table>
  </div>
<!--RECAP_BOLD-->
</div>
'''

# ---------- 📅 前日回顾（比分精选 / 大胆档 昨日命中情况）----------
import datetime as _dt


def _yesterday_of(d):
    try:
        return (_dt.datetime.strptime(d, '%Y-%m-%d') - _dt.timedelta(days=1)).strftime('%Y-%m-%d')
    except Exception:
        return None


def _norm_snap_match(m):
    """快照里缺 prob/cold/data_n 字段时补默认，以便复用今日同款排序函数。"""
    nw = dict(m)
    if not isinstance(nw.get('prob'), dict):
        nw['prob'] = {
            'home': float(m.get('prob_home') or 0),
            'draw': float(m.get('prob_draw') or 0),
            'away': float(m.get('prob_away') or 0),
        }
    nw.setdefault('cold', False)
    nw.setdefault('data_n', {})
    return nw


_RESULTS_CACHE = None


def _results_cache():
    global _RESULTS_CACHE
    if _RESULTS_CACHE is not None:
        return _RESULTS_CACHE
    import os as _os, glob as _glob
    recs = {}
    for f in sorted(_glob.glob(_os.path.join('.', 'results_history', '*.json'))):
        if _os.path.basename(f) == 'index.json':
            continue
        try:
            d = json.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        if isinstance(d, dict):
            for k, v in d.items():
                if isinstance(v, dict):
                    recs.setdefault(k, v)
    try:
        rd = json.load(open('results_data.json', encoding='utf-8'))
        if isinstance(rd, dict):
            for k, v in rd.items():
                if isinstance(v, dict):
                    recs[k] = v
    except Exception:
        pass
    _RESULTS_CACHE = recs
    return recs


def _outcome_key(score_str):
    """比数字符串 → 'home'/'draw'/'away'；解析失败返回 None。"""
    try:
        h, a = (int(x) for x in str(score_str).replace('-', ':').split(':')[:2])
    except Exception:
        return None
    return 'home' if h > a else ('away' if a > h else 'draw')


def _lookup_actual(y, home, away):
    recs = _results_cache()
    for key in (f'{y}_{home}_{away}', f'{y}_{away}_{home}'):
        rec = recs.get(key)
        if rec:
            s = rec.get('score') or rec.get('fullScore') or ''
            if isinstance(s, str) and ':' in s:
                return s
    return None


def _build_recap():
    import os as _os
    y = _yesterday_of(TODAY)
    if not y:
        return '', ''
    snap_p = f'predictions/{y}/pred_snapshot.json'
    if not _os.path.exists(snap_p):
        _note = (f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.6rem;">'
                 f'📅 前日回顾：前一日（{y}）未生成预测报告，暂无可回顾数据。</p>')
        return _note, _note
    ysnap = json.load(open(snap_p, encoding='utf-8'))
    ym = [_norm_snap_match(x) for x in (ysnap.get('matches') or [])]

    # —— 两块独立成榜（与今日同一入口：比分精选先占位，大胆档互斥分池）——
    _y_pk_t, _, _y_bd_t, _, _ = SA.split_boards(ym, _TUNING)
    y_pk_tl = [[k + (m,) for k, m in t] for t in _y_pk_t]
    y_bd_tl = [[k + (m,) for k, m in t] for t in _y_bd_t]
    for _t in y_pk_tl:
        _t.sort(key=lambda x: _numkey(x[-1]))
    for _t in y_bd_tl:
        _t.sort(key=lambda x: _numkey(x[-1]))
    y_picks = [x for t in y_pk_tl for x in t]
    y_bold = [x for t in y_bd_tl for x in t]
    rows_pk, pk_hit, pk_miss, pk_wait = '', 0, 0, 0
    _pk_probs = []
    y_i = 0
    for y_ti, y_tier in enumerate(y_pk_tl, 1):
        if y_ti >= 2:
            rows_pk += (f'<tr><td colspan="7" style="background:rgba(128,128,128,0.10);'
                        f'font-size:0.74rem;font-weight:700;color:var(--muted);'
                        f'padding:0.35rem 0.5rem;">第{y_ti}档（增量）</td></tr>')
        for (_s, _pf, _lt, _pf2, _m) in y_tier:
            y_i += 1
            _dblp = _pk_ref(_m)[2]
            _dbl = [s for s, _ in _dblp]
            _act = _lookup_actual(y, _m['home'], _m['away'])
            if _act is None:
                _res, _rcls, pk_wait = '⏳ 未出', 'tag-yellow', pk_wait + 1
            elif _act == _s:
                _res, _rcls, pk_hit = '✅ 命中', 'tag-green', pk_hit + 1
            elif _act in _dbl:
                _res, _rcls, pk_hit = '🟡 双档', 'tag-green', pk_hit + 1
            else:
                _res, _rcls, pk_miss = '❌ 未中', 'tag-red', pk_miss + 1
            if isinstance(_pf, (int, float)):
                _pk_probs.append(float(_pf))
            _dbl_txt = ' + '.join(
                f'{dash(s)} {_conf_tag(p)}'
                if isinstance(p, (int, float)) else dash(s) for s, p in _dblp)
            rows_pk += (
                f'<tr>'
                f'<td><span class="tag tag-blue">{esc(_m.get("matchNumStr") or _m.get("id"))}</span> {esc(_m["league"])}</td>'
                f'<td>{esc(_m["home"])} vs {esc(_m["away"])}</td>'
                f'<td style="font-family:monospace;font-weight:700;color:var(--accent);">{dash(_s)}</td>'
                f'<td>{_conf_tag(_pf)}</td>'
                f'<td style="font-family:monospace;font-size:0.8rem;">{_dbl_txt}</td>'
                f'<td style="font-family:monospace;">{dash(_act) if _act else "—"}</td>'
                f'<td><span class="tag {_rcls}">{_res}</span></td></tr>')

    # —— 大胆档回顾（量级档 / 极限档 vs 实际）——
    rows_bd, bd_hit, bd_miss, bd_wait = '', 0, 0, 0
    y_i = 0
    for y_ti, y_tier in enumerate(y_bd_tl, 1):
        if y_ti >= 2:
            rows_bd += (f'<tr><td colspan="7" style="background:rgba(128,128,128,0.10);'
                        f'font-size:0.74rem;font-weight:700;color:var(--muted);'
                        f'padding:0.35rem 0.5rem;">第{y_ti}档（增量）</td></tr>')
        for (_bp, _lt, _m) in y_tier:
            y_i += 1
            _e, _ep, _x, _xp = _bold_ref(_m)
            _act = _lookup_actual(y, _m['home'], _m['away'])
            if _act is None:
                _res, _rcls, bd_wait = '⏳ 未出', 'tag-yellow', bd_wait + 1
            elif _act == _e:
                _res, _rcls, bd_hit = '✅ 量级', 'tag-green', bd_hit + 1
            elif _x and _act == _x:
                _res, _rcls, bd_hit = '✅ 极限', 'tag-green', bd_hit + 1
            else:
                _res, _rcls, bd_miss = '❌ 未中', 'tag-red', bd_miss + 1
            _x_txt = dash(_x) if _x else '—'
            if _x and isinstance(_xp, (int, float)):
                _x_txt += f' {_conf_tag(_xp)}'
            rows_bd += (
                f'<tr>'
                f'<td><span class="tag tag-blue">{esc(_m.get("matchNumStr") or _m.get("id"))}</span> {esc(_m["league"])}</td>'
                f'<td>{esc(_m["home"])} vs {esc(_m["away"])}</td>'
                f'<td style="font-family:monospace;font-weight:700;color:var(--accent3);">{dash(_e)}</td>'
                f'<td>{_conf_tag(_ep)}</td>'
                f'<td style="font-family:monospace;font-weight:700;color:var(--accent);">{_x_txt}</td>'
                f'<td style="font-family:monospace;">{dash(_act) if _act else "—"}</td>'
                f'<td><span class="tag {_rcls}">{_res}</span></td></tr>')

    _pk_done, _bd_done = pk_hit + pk_miss, bd_hit + bd_miss
    _pk_avg = f' · 命中比分概率均值 {sum(_pk_probs) / len(_pk_probs):.1f}%' if _pk_probs else ''
    _summ_pk = (f'前日（{y}）比分精选：已出 {_pk_done} 场 · 命中/双档 {pk_hit} · 未中 {pk_miss}{_pk_avg}'
                + (f' · 未出 {pk_wait}' if pk_wait else ''))
    _summ_bd = (f'前日（{y}）大胆档：已出 {_bd_done} 场 · 命中 {bd_hit} · 未中 {bd_miss}'
                + (f' · 未出 {bd_wait}' if bd_wait else ''))
    _picks = (
        f'<p style="font-size:0.82rem;font-weight:700;margin:0.9rem 0 0.3rem;color:var(--accent);">'
        f'📅 前日回顾（{y} 比分精选落地）</p>\n'
        f'<div class="table-wrap"><table>\n'
        f'<thead><tr><th>编号 · 联赛</th><th>对阵</th><th>命中比分</th><th>上次概率</th>'
        f'<th>双档（概率）</th><th>实际</th><th>结果</th></tr></thead>\n'
        f'<tbody>{rows_pk}</tbody></table></div>\n'
        f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.45rem;">{_summ_pk}。'
        f'</p>'
        if rows_pk else
        f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.6rem;">📅 前日回顾：{y} 无比分精选场次。</p>')
    _bold = (
        f'<p style="font-size:0.82rem;font-weight:700;margin:0.9rem 0 0.3rem;color:var(--accent3);">'
        f'📅 前日回顾（{y} 大胆档落地）</p>\n'
        f'<div class="table-wrap"><table>\n'
        f'<thead><tr><th>编号 · 联赛</th><th>对阵</th><th>量级档</th><th>量级概率</th>'
        f'<th>极限档（概率）</th><th>实际</th><th>结果</th></tr></thead>\n'
        f'<tbody>{rows_bd}</tbody></table></div>\n'
        f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.45rem;">{_summ_bd}。'
        f'</p>'
        if rows_bd else
        f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.6rem;">📅 前日回顾：{y} 无大胆档场次。</p>')
    return _picks, _bold


# ---------- 📅 前日回顾：预测汇总各子板块（4.1~4.6）----------
# 与「今日比分精选」前日回顾同款：标题 + 表格 + 汇总行，逐个板块挂在表格下方。
_YSNAP_CACHE = {}


def _ysnap():
    """昨日快照（带缓存），返回 (y, matches)；无报告时 matches 为空。"""
    if _YSNAP_CACHE:
        return _YSNAP_CACHE.get('y'), _YSNAP_CACHE.get('ym')
    import os as _os
    y = _yesterday_of(TODAY)
    ym = []
    if y:
        p = f'predictions/{y}/pred_snapshot.json'
        if _os.path.exists(p):
            try:
                ym = [_norm_snap_match(x) for x in
                      (json.load(open(p, encoding='utf-8')).get('matches') or [])]
                ym.sort(key=_numkey)   # 回顾表按比赛编号排列（不再输出行序号）
            except Exception:
                ym = []
    _YSNAP_CACHE['y'], _YSNAP_CACHE['ym'] = y, ym
    return y, ym


def _wrap_recap(html, label='📅 前日回顾', hint=''):
    """所有「前日回顾」统一折叠（含汇总表内、比分精选、大胆档、串关）。

    在装配层统一包，避免三种回顾渲染器各写一套；空内容不落块。
    各渲染器内容自带的那行「📅 前日回顾（日期 …落地）」在此统一剥离，
    日期上移到折叠头，保证展开后整块只出现一个标题。
    """
    import re as _re
    t = (html or '').strip()
    if not t:
        return ''
    d = _re.search(r'\d{4}-\d{2}-\d{2}', html)
    if d:
        label = f'{label}（{d.group(0)}）'
    t = _re.sub(r'<p[^>]*>\s*📅\s*前日回顾（[^）]*）\s*</p>', '', t, count=1)
    t = _re.sub(r'<h3[^>]*>\s*📅\s*前日回顾\s*</h3>', '', t, count=1)
    t = t.replace('📅 前日回顾：', '')
    t = t.strip()
    if not t:
        return ''
    return _fold(label, hint, t, cls='fold-recap', head_tag='b')


def _recap_block(y, label, head, rows, summary, note):
    if not y:
        return ''
    if not rows:
        return (f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.6rem;">'
                f'📅 前日回顾：{y} 无{label}场次。</p>')
    return (f'<p style="font-size:0.82rem;font-weight:700;margin:0.9rem 0 0.3rem;color:var(--accent);">'
            f'📅 前日回顾（{y} {label}落地）</p>\n'
            f'<div class="table-wrap"><table>\n'
            f'<thead><tr>{head}</tr></thead>\n<tbody>{rows}</tbody></table></div>\n'
            f'<p style="font-size:0.78rem;color:var(--muted);margin-top:0.45rem;">{summary}。</p>')


def _mtag(m):
    return (f'<td><span class="tag tag-blue">{esc(m.get("matchNumStr") or m.get("id"))}</span> '
            f'{esc(m.get("league") or "")}</td>'
            f'<td>{esc(m["home"])} vs {esc(m["away"])}</td>')


def _actual_ha(y, m):
    """返回 (比分字符串, (主, 客))；未出或无法解析时第二项为 None。"""
    s = _lookup_actual(y, m['home'], m['away'])
    if not s:
        return None, None
    try:
        h, a = (int(x) for x in str(s).replace('-', ':').split(':')[:2])
        return s, (h, a)
    except Exception:
        return s, None


def _dir_of(m):
    ph, pd_, pa = (float(m.get('prob_home') or 0), float(m.get('prob_draw') or 0),
                   float(m.get('prob_away') or 0))
    return '主胜' if ph >= pd_ and ph >= pa else ('客胜' if pa >= pd_ else '平局')


_DIR_CN = {'home': '主胜', 'draw': '平局', 'away': '客胜'}


def _market_top(m):
    o = m.get('odds') or {}
    try:
        inv = [1 / float(o['胜']), 1 / float(o['平']), 1 / float(o['负'])]
    except Exception:
        return None
    return ['home', 'draw', 'away'][inv.index(max(inv))]


def _pmf(k, lam):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def _p_ge(k, lam):
    return max(0.0, 1.0 - sum(_pmf(i, lam) for i in range(k)))


def _mode_total(lam):
    return max(range(0, 12), key=lambda k: _pmf(k, lam))


def _market_probs(m):
    """市场去水概率（降序）。"""
    o = m.get('odds') or {}
    try:
        inv = [1 / float(o['胜']), 1 / float(o['平']), 1 / float(o['负'])]
    except Exception:
        return None
    s = sum(inv)
    if s <= 0:
        return None
    return sorted([x / s * 100 for x in inv], reverse=True)


def _rq_model_prob(m, hc, pick):
    """按当时 λ 与让球盘口，算「所选让球结果」的模型概率（%）。"""
    lh, la = float(m.get('lam_home') or 0), float(m.get('lam_away') or 0)
    if lh <= 0 or la <= 0:
        return None
    want = {'让球胜': 1, '让球平': 0, '让球负': -1}.get(pick)
    if want is None:
        return None
    MAXG = 9
    ph = [_pmf(k, lh) for k in range(MAXG)]
    pa = [_pmf(k, la) for k in range(MAXG)]
    acc = 0.0
    for h in range(MAXG):
        for a in range(MAXG):
            net = h + hc - a
            sign = 1 if net > 0 else (0 if net == 0 else -1)
            if sign == want:
                acc += ph[h] * pa[a]
    return acc * 100 if acc > 0 else None


def _recap_dir():
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '胜负预测', '', [], '', '')
    rows, hit, miss, wait, i = '', 0, 0, 0, 0
    rec, confs = {}, []
    for m in ym:
        i += 1
        pr = _dir_of(m)
        pv = {'主胜': m.get('prob_home'), '平局': m.get('prob_draw'),
              '客胜': m.get('prob_away')}.get(pr)
        st = _star_txt(m.get('stars'))
        # 「方向可信度」列只给结论词（可用/慎用/别跟）。
        # 概率与星级塞进 title：这列宽度有限，平铺会把 ★ 挤成「***」或被裁掉，
        # 而这一列要说的是「能不能跟」，不是复述概率。
        conf = _dir_cell(pv, st)
        try:
            confs.append(float(pv))
        except Exception:
            pass
        # 让球盘两格：盘口 + 让球可信度（与 4.1 主表同列、同词表）。
        hcv = None
        try:
            hcv = int(float(m.get('rq_handicap')))
        except Exception:
            pass
        pk_rq = m.get('rq_best_pick')
        if hcv is None or not pk_rq:
            rq_hc = rq_cf = '<span style="color:var(--muted);">—</span>'
        else:
            rcc = _rq_conf_of(hcv)
            pvr = _rq_model_prob(m, hcv, pk_rq)
            odp = m.get('rq_best_odds')
            ods = f'{float(odp):.2f}' if isinstance(odp, (int, float)) else ''
            rq_hc = _hc_cell(hcv)
            rq_cf = _rq_cell(pvr, rcc, pk_rq, ods)
        act, ha = _actual_ha(y, m)
        if ha is None:
            res, cls, acn = '⏳ 未出', 'tag-yellow', '—'
            wait += 1
        else:
            acn = _DIR_CN.get(_outcome_key(act)) or '—'
            if acn == pr:
                res, cls, hit = '✅ 命中', 'tag-green', hit + 1
            else:
                res, cls, miss = '❌ 未中', 'tag-red', miss + 1
            bk = _dir_bucket(pv)
            if bk:
                a = rec.setdefault(bk, [0, 0])
                a[1] += 1
                a[0] += 1 if acn == pr else 0
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td style="font-weight:700;color:var(--accent);">{pr}</td>'
                 f'<td style="white-space:nowrap;">{conf}</td>'
                 f'<td style="white-space:nowrap;">{rq_hc}</td>'
                 f'<td style="white-space:nowrap;">{rq_cf}</td>'
                 f'<td style="font-family:monospace;">{dash(act) if act else "—"}</td>'
                 f'<td>{acn}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    done = hit + miss
    pct = f'（{hit / done * 100:.0f}%）' if done else ''
    avg = f' · 方向可信度均值 {sum(confs) / len(confs):.1f}%' if confs else ''
    cs = _conf_split({k: tuple(v) for k, v in rec.items()}, _DIR_BUCKET_LAB)
    summ = (f'前日（{y}）胜负：已出 {done} 场 · 命中 {hit}{pct} · 未中 {miss}{avg}'
            + (f'｜方向可信度分档 {cs}' if cs else '')
            + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '胜负预测',
        '<th>编号 · 联赛</th><th>对阵</th><th>倾向</th><th>上次方向可信度</th>'
        '<th>让球盘</th><th>让球可信度</th>'
        '<th>实际比分</th><th>实际结果</th><th>判定</th>',
        rows, summ, '方向可信度 = 上次预测时这个方向能不能跟：倾向概率 ≥50% 可用、'
                    '40%~50% 慎用、<40% 别跟（当时概率与星级见标签悬停提示）；'
                    '让球盘 = 上次的官方让球盘口（正数为主队受让）；'
                    '让球可信度 = 上次这个让球盘能不能跟：校准概率 ≥50% 且置信度非低 '
                    '<b>可用</b>、≥42% <b>慎用</b>、其余 <b>别跟</b>'
                    '（所选结果、当时概率、置信度与赔率见标签悬停提示）；'
                    '「判定」按方向算，命中 = 实际结果与「倾向」一致。')


def _recap_score():
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '比分预测', '', [], '', '')
    rows, pk, bd, miss, wait, i = '', 0, 0, 0, 0, 0
    confs, bd_p_sum, bd_p_n = [], 0.0, 0
    for m in ym:
        i += 1
        hd = (m.get('headline') or {}).get('score') or m.get('top_score')
        hp = (m.get('headline') or {}).get('prob')
        if hp is None:
            hp = m.get('top_prob')
        ts = [(x.get('score'), x.get('prob')) for x in (m.get('top_scores') or [])]
        dbl = [(s, p) for s, p in ts[1:3] if s]
        if hp is not None:
            try:
                confs.append(float(hp))
            except Exception:
                pass
        act, ha = _actual_ha(y, m)
        if ha is None:
            res, cls = '⏳ 未出', 'tag-yellow'
            wait += 1
        elif act == hd:
            res, cls, pk = '✅ 单点', 'tag-green', pk + 1
        elif act in [s for s, _ in dbl]:
            res, cls, bd = '🟡 双档', 'tag-green', bd + 1
        else:
            res, cls, miss = '❌ 未中', 'tag-red', miss + 1
        dbl_txt = ' + '.join(
            f'{dash(s)} {_conf_tag(p)}'
            if isinstance(p, (int, float)) else dash(s) for s, p in dbl)
        for _s, _p in dbl:
            if isinstance(_p, (int, float)):
                bd_p_sum += float(_p)
                bd_p_n += 1
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td style="font-family:monospace;font-weight:700;color:var(--accent);">{dash(hd)}</td>'
                 f'<td>{_conf_tag(hp)}</td>'
                 f'<td style="font-family:monospace;font-size:0.8rem;">{dbl_txt}</td>'
                 f'<td style="font-family:monospace;">{dash(act) if act else "—"}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    done = pk + bd + miss
    avg = f' · 首选概率均值 {sum(confs) / len(confs):.1f}%' if confs else ''
    bd_avg = f' · 双档单格均值 {bd_p_sum / bd_p_n:.1f}%' if bd_p_n else ''
    summ = (f'前日（{y}）比分：已出 {done} 场 · 单点 {pk} · 双档 {bd} · 未中 {miss}{avg}{bd_avg}'
            + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '比分预测',
        '<th>编号 · 联赛</th><th>对阵</th><th>比分预测</th><th>上次概率</th>'
        '<th>双档（概率）</th><th>实际</th><th>判定</th>',
        rows, summ, '概率 = 上次预测时该比分的模型概率；单点 = 实际比分等于「比分预测」，双档命中同样计入命中。')


def _recap_goals():
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '进球数预测', '', [], '', '')
    rows = ''
    mode_hit = lean_ok = lean_n = lean_hit = miss = wait = i = 0
    p3s, mps = [], []
    for m in ym:
        lam = float(m.get('lam_total') or 0)
        if lam <= 0:
            continue
        i += 1
        p3 = _p_ge(3, lam)
        lean = '大球倾向' if p3 >= 0.58 else ('小球倾向' if p3 <= 0.42 else '均势总量')
        mode = _mode_total(lam)
        mp = _pmf(mode, lam) * 100
        p3s.append(p3 * 100)
        mps.append(mp)
        act, ha = _actual_ha(y, m)
        if ha is None:
            res, cls, tot_s = '⏳ 未出', 'tag-yellow', '—'
            wait += 1
        else:
            tot = ha[0] + ha[1]
            tot_s = f'{tot} 球'
            lean_right = (lean == '大球倾向' and tot >= 3) or (lean == '小球倾向' and tot <= 2)
            if lean != '均势总量':
                lean_n += 1
                lean_hit += 1 if lean_right else 0
            if tot == mode:
                res, cls = '✅ 众数', 'tag-green'
                mode_hit += 1
            elif lean_right:
                res, cls = '🟡 倾向对', 'tag-green'
                lean_ok += 1
            else:
                res, cls = '❌ 未中', 'tag-red'
                miss += 1
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td>{lean}</td>'
                 f'<td>{_conf_tag(p3 * 100)}</td>'
                 f'<td style="font-family:monospace;font-weight:700;color:var(--accent);">{mode} 球</td>'
                 f'<td>{_conf_tag(mp)}</td>'
                 f'<td style="font-family:monospace;">{tot_s}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    done = mode_hit + lean_ok + miss
    lb = f' · 倾向对 {lean_ok}' if lean_ok else ''
    lb2 = f' · 大/小球方向 {lean_hit}/{lean_n}' if lean_n else ''
    av = (f' · P(≥3) 均值 {sum(p3s) / len(p3s):.1f}% · 众数档均值 {sum(mps) / len(mps):.1f}%'
          if p3s else '')
    summ = (f'前日（{y}）进球数：已出 {done} 场 · 众数命中 {mode_hit}{lb}{lb2}{av}'
            + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '进球数预测',
        '<th>编号 · 联赛</th><th>对阵</th><th>总进球倾向</th><th>P(≥3 球)</th>'
        '<th>最可能总进球</th><th>该档概率</th><th>实际</th><th>判定</th>',
        rows, summ, 'P(≥3 球) 与大/小球倾向同为上次口径；该档概率 = 最可能总进球这一档的泊松概率。'
                    '众数 = 实际总进球等于「最可能总进球」；倾向对 = 大/小球方向正确但众数偏差。')


def _lookup_half(y, home, away):
    """半场比分（半全场复盘用）；未归档或缺失返回 None。"""
    recs = _results_cache()
    for key in (f'{y}_{home}_{away}', f'{y}_{away}_{home}'):
        rec = recs.get(key)
        if rec:
            s = rec.get('halfScore') or ''
            if isinstance(s, str) and ':' in s:
                return s
    return None


def _parse_ah(s):
    """'0:1' → (0, 1)；不可解析返回 None。"""
    try:
        a, b = str(s).replace('-', ':').split(':')[:2]
        return int(a), int(b)
    except Exception:
        return None


def _htft_rt(r):
    """比分 → 半场/全场结果字（主/平/客）。"""
    return '主' if r[0] > r[1] else ('平' if r[0] == r[1] else '客')


def _htft_top_of(m):
    """半全场 top3：优先快照 htft.top；老快照无该字段时按当时 λ 用引擎同一实现复算。

    二者等价（84 场实测 84/84 一致），复算只为让历史场次也能进复盘。
    """
    top = (m.get('htft') or {}).get('top') or []
    if top:
        return [(t[0], t[1]) for t in top]
    lh, la = float(m.get('lam_home') or 0), float(m.get('lam_away') or 0)
    if lh <= 0 or la <= 0:
        return []
    try:
        from _calc_engine import htft_analysis
        return htft_analysis(lh, la)['top']
    except Exception:
        return []


def _recap_htft():
    """半全场落地复盘：首选命中 / 前二 / 前三（与今日卡片 top3 同口径）。"""
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '半全场预测', '', [], '', '')
    rows, pk, s2, s3, miss, wait, skip = '', 0, 0, 0, 0, 0, 0
    confs = []
    for m in ym:
        top = _htft_top_of(m)
        if not top:
            skip += 1
            continue
        _act, fu = _actual_ha(y, m)
        hf = _lookup_half(y, m['home'], m['away'])
        h_hf, h_fu = _parse_ah(hf), fu
        if h_hf is None or h_fu is None:
            res, cls = '⏳ 未出', 'tag-yellow'
            wait += 1
            act_txt = dash(_act) if _act else '—'
            atag = ''
        else:
            act = f'{_htft_rt(h_hf)}/{_htft_rt(h_fu)}'
            act_txt = f'{dash(hf)} → {dash(_act)}'
            atag = f' <span style="color:var(--muted);">{act}</span>'
            labs = [t[0] for t in top]
            if isinstance(top[0][1], (int, float)):
                confs.append(float(top[0][1]))
            if act == labs[0]:
                res, cls, pk = '✅ 首选', 'tag-green', pk + 1
            elif act in labs[:2]:
                res, cls, s2 = '🟡 前二', 'tag-green', s2 + 1
            elif act in labs[:3]:
                res, cls, s3 = '🟡 前三', 'tag-green', s3 + 1
            else:
                res, cls, miss = '❌ 未中', 'tag-red', miss + 1
        first = top[0]
        rest = ' · '.join(f'{esc(s)} {_conf_tag(p, 1, HTFT_HI, HTFT_MID)}' for s, p in top[1:])
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td style="white-space:nowrap;font-weight:700;color:var(--accent);">{esc(first[0])}</td>'
                 f'<td>{_conf_tag(first[1], 1, HTFT_HI, HTFT_MID)}</td>'
                 f'<td style="white-space:nowrap;font-size:0.8rem;">{rest or "—"}</td>'
                 f'<td style="font-family:monospace;white-space:nowrap;">{act_txt}{atag}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    done = pk + s2 + s3 + miss
    if not done and not wait:
        return _recap_block(y, '半全场预测', '', [], '', '')
    avg = f' · 首选概率均值 {sum(confs) / len(confs):.1f}%' if confs else ''
    summ = (f'前日（{y}）半全场：已出 {done} 场 · 首选 {pk} · 前二 {s2} · 前三 {s3}'
            f' · 未中 {miss}{avg}' + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '半全场预测',
        '<th>编号 · 联赛</th><th>对阵</th><th>首选</th><th>概率</th><th>次选 · 三选</th>'
        '<th>实际（半场 → 全场）</th><th>判定</th>',
        rows, summ, '半全场 = 半场结果/全场结果九宫格，半场 λ 取全场的 0.377（本库 6854 场'
                    '带半场比分赛事实测进球占比）；首选/前二/前三即该分布概率最高的 1/2/3 个'
                    '组合，命中按所含档位计。')


def _recap_rq():
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '让球盘', '', [], '', '')
    rows, hit, miss, wait, i = '', 0, 0, 0, 0
    rec, probs = {}, []
    for m in ym:
        pick = m.get('rq_best_pick')
        hc = m.get('rq_handicap')
        if not pick or hc in (None, ''):
            continue
        try:
            hc = int(float(hc))
        except Exception:
            continue
        i += 1
        pv = _rq_model_prob(m, hc, pick)
        rc = _rq_conf_of(hc)
        od = m.get('rq_best_odds')
        if pv is not None:
            probs.append(pv)
        act, ha = _actual_ha(y, m)
        if ha is None:
            res, cls, real = '⏳ 未出', 'tag-yellow', '—'
            wait += 1
        else:
            net = ha[0] + hc - ha[1]
            real = '让球胜' if net > 0 else ('让球平' if net == 0 else '让球负')
            if real == pick:
                res, cls, hit = '✅ 命中', 'tag-green', hit + 1
            else:
                res, cls, miss = '❌ 未中', 'tag-red', miss + 1
            bk = _rq_bucket(pv, rc)
            if bk:
                a = rec.setdefault(bk, [0, 0])
                a[1] += 1
                a[0] += 1 if real == pick else 0
        od_s = f'{float(od):.2f}' if isinstance(od, (int, float)) else '—'
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td style="font-family:monospace;">{hc:+d}</td>'
                 f'<td style="font-weight:700;color:var(--accent3);">{esc(pick)}</td>'
                 f'<td style="white-space:nowrap;">{_rq_cell(pv, rc, pick, od_s)}</td>'
                 f'<td>{_conf_tag(pv)}</td>'
                 f'<td style="font-family:monospace;color:var(--muted);">{od_s}</td>'
                 f'<td style="font-family:monospace;">{dash(act) if act else "—"}</td>'
                 f'<td style="font-family:monospace;">{real}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    done = hit + miss
    pct = f'（{hit / done * 100:.0f}%）' if done else ''
    avg = f' · 概率均值 {sum(probs) / len(probs):.1f}%' if probs else ''
    cs = _conf_split(rec, _RQ_BUCKET_LAB)
    summ = (f'前日（{y}）让球：已出 {done} 场 · 命中 {hit}{pct} · 未中 {miss}{avg}'
            + (f'｜让球可信度分档 {cs}' if cs else '')
            + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '让球盘',
        '<th>编号 · 联赛</th><th>对阵</th><th>让球盘</th><th>预测</th>'
        '<th>上次让球可信度</th><th>上次概率</th>'
        '<th>当时赔率</th><th>实际比分</th><th>实际让球</th><th>判定</th>',
        rows, summ, '让球可信度 = 上次这个让球盘能不能跟：校准概率 ≥50% 且置信度非低 '
                    '<b>可用</b>、≥42% <b>慎用</b>、其余 <b>别跟</b>'
                    '（当时概率、置信度与赔率见标签悬停提示）；'
                    '上次概率 = 按当时 λ 与盘口算出的该让球结果模型概率；'
                    '让球盘负数为主队让球，实际让球 = 主队进球 + 让球盘 − 客队进球。')


def _recap_upset():
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '冷门风险', '', [], '', '')
    rows = ''
    agg = {}
    wait = i = 0
    ups = []
    for m in ym:
        i += 1
        lv = m.get('upset_level') or '—'
        pr = m.get('upset_prob')
        pr_s = f'{float(pr):.1f}%' if isinstance(pr, (int, float)) else '—'
        if isinstance(pr, (int, float)):
            ups.append(float(pr))
        mt = _market_top(m)
        mp = _market_probs(m)
        mp_s = _conf_tag(mp[0]) if mp else '—'
        act, ha = _actual_ha(y, m)
        if ha is None or not mt:
            res, cls, acn = '⏳ 未出', 'tag-yellow', '—'
            wait += 1
        else:
            acn = _DIR_CN.get(_outcome_key(act)) or '—'
            cold = _outcome_key(act) != mt
            res, cls = ('🔴 爆冷', 'tag-red') if cold else ('✅ 未爆', 'tag-green')
            a = agg.setdefault(lv, [0, 0])
            a[0] += 1
            a[1] += 1 if cold else 0
        lv_cls = 'tag-red' if lv == '高' else ('tag-yellow' if lv == '中' else 'tag-green')
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td><span class="tag {lv_cls}">{lv}</span></td>'
                 f'<td style="font-family:monospace;">{pr_s}</td>'
                 f'<td>{_DIR_CN.get(mt) if mt else "—"}</td>'
                 f'<td>{mp_s}</td>'
                 f'<td>{acn}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    parts = []
    for lv in ('高', '中', '低'):
        if agg.get(lv) and agg[lv][0]:
            n, c = agg[lv]
            parts.append(f'{lv}风险 {c}/{n}（{c / n * 100:.0f}%）')
    done = sum(v[0] for v in agg.values())
    avg = f' · 冷门概率均值 {sum(ups) / len(ups):.1f}%' if ups else ''
    summ = (f'前日（{y}）冷门：已出 {done} 场 · 实际爆冷 {sum(v[1] for v in agg.values())}{avg}'
            + ('｜' + ' · '.join(parts) if parts else '')
            + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '冷门风险',
        '<th>编号 · 联赛</th><th>对阵</th><th>风险</th><th>冷门概率</th>'
        '<th>市场首选</th><th>首选概率</th><th>实际结果</th><th>是否爆冷</th>',
        rows, summ, '冷门概率为上次预测值，首选概率为市场去水后该方向概率；'
                    '爆冷 = 实际结果与「市场首选」方向不一致（含平局）。')


def _recap_big():
    y, ym = _ysnap()
    if not ym:
        return _recap_block(y, '大比分观察', '', [], '', '')
    rows, cnt6, done, wait, i, exp = '', 0, 0, 0, 0, 0.0
    p6s = []
    for m in ym:
        i += 1
        lam = float(m.get('lam_total') or 0)
        if lam <= 0:
            continue
        p6 = _p_ge(6, lam) * 100
        p6s.append(p6)
        act, ha = _actual_ha(y, m)
        if ha is None:
            res, cls, tot_s = '⏳ 未出', 'tag-yellow', '—'
            wait += 1
        else:
            tot = ha[0] + ha[1]
            tot_s = f'{tot} 球'
            done += 1
            exp += p6 / 100
            if tot >= 6:
                res, cls, cnt6 = '🔴 6+', 'tag-red', cnt6 + 1
            else:
                res, cls = '✅ 未出', 'tag-green'
        rows += (f'<tr>'
                 f'{_mtag(m)}'
                 f'<td style="font-family:monospace;color:var(--muted);">{lam:.2f}</td>'
                 f'<td>{_conf_tag(p6)}</td>'
                 f'<td style="font-family:monospace;">{tot_s}</td>'
                 f'<td><span class="tag {cls}">{res}</span></td></tr>')
    avg = f' · P(6+) 均值 {sum(p6s) / len(p6s):.1f}%' if p6s else ''
    summ = (f'前日（{y}）大比分：已出 {done} 场 · 实际 6+ {cnt6} 场 · 模型期望 {exp:.2f} 场{avg}'
            + (f' · 未出 {wait}' if wait else ''))
    return _recap_block(
        y, '大比分观察',
        '<th>编号 · 联赛</th><th>对阵</th><th>λ 总分</th><th>P(6+)</th><th>实际总进球</th><th>是否 6+</th>',
        rows, summ, 'P(6+) 与 λ 总分均为上次预测值，由该场 λ 总分按泊松累加得到，供对照实际是否出现 6 球以上。')


def _build_parlay_recap():
    """串关推荐下的「前日回顾」：按昨日**已发布报告**的串关表格逐腿核对赛果。

    数据源 = predictions/<昨日>/index.html 的串关表（= 当时实发内容，不受后续口径迭代影响）；
    赛果走 _lookup_actual（results_history 官方锚）；另附当日单场战绩（复用 gen_review 口径）。
    """
    import os as _os
    import re as _re
    y = _yesterday_of(TODAY)
    if not y:
        return ''

    def _wrap(inner):
        return ('<div class="parlay-section">\n  <h3>📅 前日回顾</h3>\n  ' + inner + '\n</div>\n')

    page_p = f'predictions/{y}/index.html'
    if not _os.path.exists(page_p):
        return _wrap(f'<div class="parlay-note">前一日（{y}）未生成预测报告，无可回顾的串关。</div>')
    html = open(page_p, encoding='utf-8').read()

    # 逐腿概率回填：用当日快照里的编号 → 上次预测概率
    _yy, _ym = _ysnap()
    _idx = {}
    for _m in _ym:
        _k = _re.sub(r'\s+', '', str(_m.get('matchNumStr') or _m.get('id') or ''))
        if _k:
            _idx[_k] = _m

    _KIND = {'方向串关': 'direction', '信心串关': 'score', '冷门串关': 'score'}
    _DKEY = {'主胜': 'home', '平局': 'draw', '客胜': 'away'}
    groups = []
    for cls in ('parlay-confident', 'parlay-upset'):
        for row in _re.findall(r'<tr class="%s">(.*?)</tr>' % cls, html, _re.S):
            cells = _re.findall(r'<td[^>]*>(.*?)</td>', row, _re.S)
            if len(cells) < 2:
                continue
            name = _re.sub(r'\s+', ' ', _re.sub(r'<[^>]+>', ' ', cells[0])).strip()
            mh = _re.match(r'(方向串关|信心串关|冷门串关)\s*([A-D])', name)
            if not mh:
                continue
            prefix, gname = mh.group(1), mh.group(2)
            label, kind = prefix, _KIND[prefix]
            combo = _re.sub(r'<[^>]+>', '', cells[1]).strip()
            legs_html, n_bad, n_wait = [], 0, 0
            leg_p, n_leg = [], 0
            for leg in combo.split('×'):
                m2 = _re.match(r'\s*\[([^\]]+)\](.+?)vs(.+?)\s+(\S+)\s*$', leg)
                if not m2:
                    continue
                num, home, away = m2.group(1).strip(), m2.group(2).strip(), m2.group(3).strip()
                pick = m2.group(4).strip()
                pick_sc = pick.replace('-', ':')
                n_leg += 1
                # 上次预测概率：方向腿取该方向概率，比分腿取该比分格概率
                pv = None
                _mm = _idx.get(_re.sub(r'\s+', '', num))
                if _mm is not None:
                    if kind == 'direction':
                        pv = {'主胜': _mm.get('prob_home'), '平局': _mm.get('prob_draw'),
                              '客胜': _mm.get('prob_away')}.get(pick)
                    else:
                        for _x in (_mm.get('top_scores') or []):
                            if str(_x.get('score') or '').replace('-', ':') == pick_sc:
                                pv = _x.get('prob')
                                break
                if isinstance(pv, (int, float)):
                    leg_p.append(float(pv))
                act = _lookup_actual(y, home, away)
                if act is None:
                    ok, n_wait = None, n_wait + 1
                elif kind == 'direction':
                    ok = _DKEY.get(pick) == _outcome_key(act)
                else:
                    ok = pick_sc == act.replace('-', ':')
                if act is None:
                    _mark, _mc = '⏳ 待赛果', 'var(--muted)'
                else:
                    _mark, _mc = ('✅', 'var(--accent2)') if ok else ('❌', 'var(--accent3)')
                    n_bad += 0 if ok else 1
                _show = pick_sc if kind == 'score' else pick
                legs_html.append(
                    f'<span class="tag tag-blue">{esc(num)}</span> {esc(home)} vs {esc(away)} '
                    f'<b style="font-family:monospace;">{esc(_show)}</b> '
                    f'{_conf_tag(pv)} '
                    f'<span style="color:{_mc};font-weight:700;">{_mark}</span>'
                    + (f' <span style="color:var(--muted);font-size:0.76rem;">实际 {esc(act)}</span>' if act else ''))
            if not legs_html:
                continue
            if n_wait:
                _v, _vc = '⏳ 待赛果', 'var(--muted)'
            elif n_bad == 0:
                _v, _vc = '✅ 全中', 'var(--accent2)'
            else:
                _v, _vc = f'❌ 挂 {n_bad} 腿', 'var(--accent3)'
            _gp = None
            if n_leg and len(leg_p) == n_leg:
                _gp = 1.0
                for _p in leg_p:
                    _gp *= _p / 100.0
                _gp *= 100
            groups.append({'label': label, 'name': gname, 'kind': kind, 'legs': legs_html,
                           'gp': _gp,
                           'verdict': f'<span style="font-weight:700;color:{_vc};">{_v}</span>'})

    if not groups:
        return _wrap(f'<div class="parlay-note">前一日（{y}）报告无串关表格，无可回顾内容。</div>')

    rows = ''
    for g in groups:
        _gp_txt = (f'<br><span style="font-size:0.72rem;color:var(--muted);">整组概率 {g["gp"]:.2f}%</span>'
                   if isinstance(g.get('gp'), (int, float)) else '')
        rows += ('<tr><td><strong>' + esc(g['label']) + ' ' + esc(g['name']) + '</strong>'
                 '<br><span style="font-size:0.72rem;color:var(--muted);">'
                 + ('方向腿' if g['kind'] == 'direction' else '比分腿') + '</span>' + _gp_txt + '</td>'
                 '<td class="cell-left" style="font-size:0.84rem;line-height:1.75;">' + '<br>'.join(g['legs']) + '</td>'
                 '<td>' + g['verdict'] + '</td></tr>')
    _d = [g for g in groups if g['kind'] == 'direction']
    _s = [g for g in groups if g['kind'] == 'score']
    _full = sum(1 for g in groups if g['verdict'].find('全中') >= 0)
    _summ = (f'前日（{y}）共 {len(groups)} 组串关：方向 {len(_d)} 组、比分 {len(_s)} 组，全部命中 {_full} 组。')
    _kpi = ''
    try:
        import gen_review as _GR
        _, _rows = _GR.day_rows(y)
        if _rows:
            _n, _dh, _hh, _bh = _GR.tally(_rows)
            if _n:
                _kpi = (f' 当日单场战绩：方向 <b>{_dh}/{_n}</b>（{_dh / _n * 100:.0f}%）、'
                        f'比分单点 <b>{_hh}/{_n}</b>、双档 <b>{_bh}/{_n}</b>（{_bh / _n * 100:.0f}%）。')
    except Exception:
        pass
    return _wrap(
        '<div class="table-wrap"><table>\n'
        '<thead><tr><th>组别</th><th>逐腿核对（预测 · 上次概率 · 结果）</th><th>整组</th></tr></thead>\n'
        '<tbody>' + rows + '</tbody></table></div>\n'
        f'  <div class="parlay-note">{_summ}{_kpi} 概率为上次预测值，整组概率 = 各腿相乘；'
        '赛果取官方锚；方向腿错一场即整组挂，比分腿同理。</div>')


recap_picks, recap_bold = _build_recap()
picks_sec = picks_sec.replace('<!--RECAP_PICKS-->',
                              _wrap_recap(recap_picks, '📅 前日回顾 · 比分精选'))
bold_sec = bold_sec.replace('<!--RECAP_BOLD-->',
                            _wrap_recap(recap_bold, '📅 前日回顾 · 大胆档'))
strategy_sec = strategy_sec.replace('<!--RECAP_PARLAY-->',
                                    _wrap_recap(_build_parlay_recap(), '📅 前日回顾 · 串关'))
# 预测汇总六个子板块：各自表格下方挂前日回顾，与比分精选同款，全部折叠
summary4_sec = (summary4_sec
                .replace('<!--RECAP_DIR-->', _wrap_recap(_recap_dir(), '📅 前日回顾 · 方向预测'))
                .replace('<!--RECAP_SCORE-->', _wrap_recap(_recap_score(), '📅 前日回顾 · 比分预测'))
                .replace('<!--RECAP_GOALS-->', _wrap_recap(_recap_goals(), '📅 前日回顾 · 进球数'))
                .replace('<!--RECAP_HTFT-->', _wrap_recap(_recap_htft(), '📅 前日回顾 · 半全场'))
                .replace('<!--RECAP_RQ-->', _wrap_recap(_recap_rq(), '📅 前日回顾 · 让球盘'))
                .replace('<!--RECAP_UPSET-->', _wrap_recap(_recap_upset(), '📅 前日回顾 · 冷门风险'))
                .replace('<!--RECAP_BIG-->', _wrap_recap(_recap_big(), '📅 前日回顾 · 大比分观察')))
# ── 浮动章节导航（右侧目录 + 滚动高亮，窄屏自动折叠为悬浮按钮）────────────
# 自包含：自动扫描页面内所有 h2/h3，按需分配锚点 id 并生成目录项，
# 因此板块增减时无需同步维护列表；历史报告回填也复用同一段代码。
TOC_BLOCK = '''
<style>
  h2, h3 { scroll-margin-top: 1.2rem; }
  .toc-nav {
    /* 容器 1080px 居中 ⇒ 内容右缘距视口右 = (100vw-1080)/2。
       定位须满足 right + width ≤ 该间距 - 16px，否则会压住正文。 */
    --toc-w: 140px;
    position: fixed; top: 50%;
    right: clamp(8px, calc((100vw - 1080px) / 2 - var(--toc-w) - 16px), 32px);
    transform: translateY(-50%); width: var(--toc-w); max-height: 76vh; overflow-y: auto;
    background: rgba(255,255,255,0.96); border: 1px solid rgba(0,0,0,0.09);
    border-radius: 10px; padding: 0.7rem 0.5rem; z-index: 60;
    box-shadow: 0 4px 22px rgba(0,0,0,0.09); font-size: 0.78rem;
    scrollbar-width: thin;
  }
  @media (min-width: 1600px) { .toc-nav { --toc-w: 168px; font-size: 0.8rem; } }
  .toc-nav::-webkit-scrollbar { width: 4px; }
  .toc-nav::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.16); border-radius: 2px; }
  .toc-head {
    font-size: 0.68rem; font-weight: 700; letter-spacing: 0.1em; color: var(--muted, #6c757d);
    padding: 0 0.55rem 0.45rem; border-bottom: 1px solid rgba(0,0,0,0.08); margin-bottom: 0.35rem;
  }
  .toc-list { list-style: none; margin: 0; padding: 0; }
  .toc-nav a {
    display: block; padding: 0.32rem 0.55rem; color: var(--muted, #6c757d); text-decoration: none;
    border-left: 2px solid transparent; border-radius: 0 4px 4px 0; line-height: 1.42;
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap; transition: none;
  }
  .toc-nav a:hover { color: var(--ink, #1a1a2e); background: rgba(0,0,0,0.045); }
  .toc-nav a.lv3 { padding-left: 1.05rem; font-size: 0.72rem; opacity: 0.9; }
  .toc-nav a.active {
    color: var(--accent, #e63946); border-left-color: var(--accent, #e63946);
    background: rgba(230,57,70,0.08); font-weight: 600;
  }
  .toc-toggle {
    position: fixed; right: 14px; bottom: 22px; width: 46px; height: 46px; border-radius: 50%;
    border: none; background: var(--accent, #e63946); color: #fff; font-size: 1.15rem;
    cursor: pointer; z-index: 61; box-shadow: 0 4px 14px rgba(230,57,70,0.36);
    display: flex; align-items: center; justify-content: center;
  }
  .toc-mask { position: fixed; inset: 0; background: rgba(0,0,0,0.28); z-index: 59; }
  /* 返回顶部：与目录按钮同侧堆叠，避开已被 toc-toggle 占用的 bottom:22px */
  .back-top {
    position: fixed; right: 14px; bottom: 22px; width: 46px; height: 46px; border-radius: 50%;
    border: 1px solid currentColor; background: #fff; color: var(--accent, #e63946);
    cursor: pointer; z-index: 62; box-shadow: 0 4px 14px rgba(0,0,0,0.16);
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1px;
    opacity: 0; visibility: hidden; transform: translateY(8px);
    transition: opacity 0.18s ease, transform 0.18s ease, visibility 0.18s;
  }
  .back-top.show { opacity: 1; visibility: visible; transform: translateY(0); }
  .back-top:hover { background: rgba(230,57,70,0.08); }
  .bt-ico { font-size: 1.02rem; font-weight: 700; line-height: 1; }
  .bt-txt { font-size: 0.56rem; line-height: 1; letter-spacing: 0.04em; }
  @media (max-width: 1399px) { .back-top { bottom: 78px; } }
  @media print { .back-top { display: none !important; } }
  @media (min-width: 1400px) { .toc-toggle { display: none; } }
  @media (max-width: 1399px) {
    .toc-nav {
      --toc-w: 210px; right: 12px;
      transform: translateY(-50%) translateX(calc(100% + 26px));
      transition: transform 0.24s ease; max-height: 70vh; font-size: 0.82rem;
    }
    .toc-nav.open { transform: translateY(-50%) translateX(0); }
  }
</style>
<nav id="tocNav" class="toc-nav" aria-label="章节导航">
  <div class="toc-head">目录</div>
  <ul class="toc-list" id="tocList"></ul>
</nav>
<button id="tocToggle" class="toc-toggle" type="button" aria-label="打开章节目录" aria-expanded="false">&#9776;</button>
<button id="backTop" class="back-top" type="button" aria-label="返回顶部" title="返回顶部"><span class="bt-ico">&#8593;</span><span class="bt-txt">顶部</span></button>
<script>
(function () {
  var nav = document.getElementById('tocNav');
  var list = document.getElementById('tocList');
  var btn = document.getElementById('tocToggle');
  if (!nav || !list) return;
  var scope = document.querySelector('body > .container') || document.body;
  // 目录只收主章节：前日回顾 · 明细折叠、动态校准 · 附录、串关表内两个子标题均不进目录
  // （第六节只留「六、串关推荐」一项）；滚动高亮仍按全量标题计算，
  // 命中被排除标题时回退到前一个已入目录标题。
  var SKIP_TOC = /前日回顾|动态校准|^(方向|比分)串关推荐$/;
  var heads = [].filter.call(scope.querySelectorAll('h2, h3'), function (h) {
    return (h.textContent || '').trim().length > 0;
  });
  var tocHeads = heads.filter(function (h) {
    return !SKIP_TOC.test((h.textContent || '').trim());
  });
  if (!tocHeads.length) { nav.style.display = 'none'; if (btn) btn.style.display = 'none'; return; }

  var seq = 0;
  tocHeads.forEach(function (h) {
    var txt = (h.textContent || '').trim().replace(/\\s+/g, ' ');
    if (!h.id) h.id = 'sec-' + (++seq);
    var a = document.createElement('a');
    a.href = '#' + h.id;
    a.textContent = txt;
    a.title = txt;
    if (h.tagName.toLowerCase() === 'h3') a.className = 'lv3';
    a.addEventListener('click', function () {
      // 目标标题藏在折叠区里时先展开，否则目录跳转会落到不可见位置
      var d = h.closest('details.fold');
      if (d && !d.open) d.open = true;
      closeNav();
    });
    var li = document.createElement('li');
    li.appendChild(a);
    list.appendChild(li);
  });

  var links = [].slice.call(list.querySelectorAll('a'));
  var mask = null;

  function closeNav() {
    nav.classList.remove('open');
    if (btn) btn.setAttribute('aria-expanded', 'false');
    if (mask) { mask.remove(); mask = null; }
  }
  if (btn) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) {
      mask = document.createElement('div');
      mask.className = 'toc-mask';
      mask.addEventListener('click', closeNav);
      document.body.appendChild(mask);
    } else if (mask) { mask.remove(); mask = null; }
  });

  var current = tocHeads[0];
  function spy() {
    var atBottom = (window.innerHeight + window.scrollY) >= (document.documentElement.scrollHeight - 4);
    var pick = tocHeads[0];
    if (atBottom) {
      for (var k = heads.length - 1; k >= 0; k--) {
        if (heads[k].offsetParent !== null) { pick = heads[k]; break; }
      }
    } else {
      for (var i = 0; i < heads.length; i++) {
        // 未展开的折叠区里标题不可见，跳过，避免目录高亮到隐藏项
        if (heads[i].offsetParent === null) continue;
        if (heads[i].getBoundingClientRect().top <= 140) pick = heads[i];
      }
    }
    // 目录未收录的标题 → 高亮回退到它之前最近的一个已收录标题
    if (SKIP_TOC.test((pick.textContent || '').trim())) {
      for (var j = heads.indexOf(pick) - 1; j >= 0; j--) {
        if (!SKIP_TOC.test((heads[j].textContent || '').trim())) { pick = heads[j]; break; }
      }
    }
    if (pick === current) return;
    current = pick;
    var activeId = '#' + pick.id;
    links.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === activeId); });
    var act = list.querySelector('a.active');
    if (act && nav.classList.contains('open') === false) {
      var nr = nav.getBoundingClientRect(), ar = act.getBoundingClientRect();
      if (ar.top < nr.top + 30 || ar.bottom > nr.bottom - 8) {
        nav.scrollTop += (ar.top - nr.top) - (nav.clientHeight / 2) + (ar.height / 2);
      }
    }
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { spy(); ticking = false; });
  }, { passive: true });
  window.addEventListener('resize', spy, { passive: true });
  spy();
})();
</script>'''

FOLD_JS = '''<script>
(function () {
  var ds = [].slice.call(document.querySelectorAll('details.fold[data-fold]'));
  // 打印前展开所有折叠，避免纸面缺内容
  window.addEventListener('beforeprint', function () {
    ds.forEach(function (d) { d.open = true; });
  });
})();
(function () {
  var b = document.getElementById('backTop');
  if (!b) return;
  var queued = false;
  function upd() {
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    b.classList.toggle('show', y > 400);
    queued = false;
  }
  window.addEventListener('scroll', function () {
    if (queued) return;
    queued = true;
    if (window.requestAnimationFrame) window.requestAnimationFrame(upd);
    else upd();
  }, { passive: true });
  b.addEventListener('click', function () {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    try { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); }
    catch (e) { window.scrollTo(0, 0); }
  });
  upd();
})();
</script>'''

page = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>2026-{TODAY[5:]} 竞彩足球深度分析报告</title>
{CSS}
</head>
<body>

<!-- Hero区域 -->
<div class="hero">
  <div class="container">
    <h1>{TODAY} 竞彩足球深度分析报告</h1>
    <div class="subtitle">AI泊松模型V3.3 · 市场概率混合(总量守恒) · 比分矩阵对齐发布三率 · 让球盘联合校准 · 冷门风险分层 · 大比分(6+/7+)观察 · H2H方向性再分配 · 主客场分拆λ · {len(MATCHES)}场比赛全面覆盖</div>
    <div class="subtitle">数据更新时间: {now} (北京时间)</div>
    <div class="disclaimer">⚠️ 本报告仅供数据分析参考，不构成投注建议。理性购彩，量力而行。</div>
  </div>
</div>

<div class="container">

{picks_sec}
{bold_sec}
{overview_sec}
{chart_sec}
{deep_sec}
{summary4_sec}
{league_sec}
{strategy_sec}
{calib_sec}

</div>

<div class="footer">
  <div class="container">
    <p><strong>数据来源：</strong>P0级（官方赔率数据，网易彩票） | P1级（联赛积分榜来源 中国体育彩票 sporttery.cn；H2H 与赛程来源 7m.com.cn / data.7m.com.cn） | P2级（伤停与赛前名单：Lineups Today / 香港赛马会赛前简报 / 德甲与荷甲官方）</p>
    <p style="margin-top:0.5rem;">AI泊松模型V3.3 · 指数衰减加权 · 主客场分拆λ · xG融合 · H2H总量因子+方向性再分配 · 市场概率混合(80%,总量守恒) · Platt校准 · 比分矩阵对齐发布三率 · 让球盘联合校准 · 冷门风险分层 · 大比分(6+/7+)观察 · 动态校准 · 零封修正</p>
    <p style="margin-top:0.5rem;">报告生成时间: {TODAY} | 仅供数据分析参考，不构成投注建议</p>
  </div>
</div>
{TOC_BLOCK}
{FOLD_JS}
</body>
</html>'''

out = f'predictions/{TODAY}/index.html'
# 新比赛日的目录不会被任何前序步骤创建，缺了会直接 FileNotFoundError（2026-11-03 实撞）
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, 'w', encoding='utf-8') as f:
    f.write(page)
print(f'已生成 {out}: {len(page)} 字符, {len(MATCHES)} 场卡片, 串关 {len(parlays)} 组')

# 赛前因子影子归档（伤停/阵容/天气/情报）：必须在这里跑——各源由 _ensure_side_data()
# 在本文件开头抓齐，且早于此处的 _calc_engine.py 拿不到当日对阵。观察态，不改预测。
try:
    import _archive_prematch as _AP
    _AP.sync(TODAY)
except Exception as _e:  # noqa: BLE001
    print(f'  [warn] 赛前因子归档失败: {_e}')
