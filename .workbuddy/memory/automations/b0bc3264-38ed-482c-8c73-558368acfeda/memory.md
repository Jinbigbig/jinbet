# 自动化 b0bc3264 执行记忆（JinBet 每日流水线）

## 2027-01-02（11:32 常规触发）— 全链跑通，22 场
- 步骤0：master `147ec1e1`（3410 行/`变更判定`=3），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/341（备份 `_hist_backup_2027-01-02`）；ODDS 4284（回填更新 4167/新增 0），results_data 4349→4350（`[变更判定]` 新增 1，解析 47 场）；无陈旧 batch。本地 gh-pages 快进 3 个 12-31 数据提交至 b59de8d6。
- 22 场（周六001–022：澳超1/意甲5/西甲4/英超6/法甲5/葡超1），赔率 22/22（2 场比分盘反推 1X2）；H2H≥3 0/22、排名 6/22（7M 12 队）；2.5 5 联赛（澳超无 7M 映射）；2.55 体彩 48 项成功/合计 49。
- 2.6：伤停 28 队（本日无德甲荷甲）；天气步骤3后 22/22（002/004/013/018 恶劣、015/019 需留意）；裁判 11 场无当对阵；红彩 22/22 有内容、missing 空；情报 22/22 场 132 条。
- 步骤3：Platt n 链路五标记 22/22 齐；动态校准 factor 1.063；DRIFT 仍 league_baselines；头条落位 22/22、变更 6 场。
- 步骤4：507916 字符 / 22 卡 / 串关 4 组（方向A 3串1@2.15 41.0%、方向B@2.31 41.8%、信心A@326.62、信心B@336.38、冷门A@192.94、冷门B@223.92）；2 档：比分精选 12（6+6：002/006/008/010/018/020 + 001/005/009/011/012/022）、大胆档 8（4+4：003/007/015/016 + 013/014/017/021）；红线 grep 0；体彩「中国体育彩票」7 处、7M 0；根 index.html 无 data-page-node-id。
- 4.5：复盘 01-01（9 场）：方向 5/9=56%、单点 1/9=11%、双档 4/9=44%、半全 3/9=33%、总进球 3/9=33%、λ偏差 -0.08；前日 -4.21（1 场）反号且回阈值内 → 不触发重拟合；方向 56% 非 <50%。
- 4.6：94 天，**采纳新参数**：`pk_lambda_caps[2] 3.0→3.8`、`pk_degen_down 0.9→0.8`、`bd_total_shift -1→0`、`bd_min_total 3→2`（pk base 57.22→57.97 adopt=True；bd base 21.91→28.35、holdout 15.48→18.39 adopt=True）→ 已重跑报告并提交 selection_tuning.json。
- 发布：显式暂存（`git add -u -- . ':(exclude)_calc_engine.py' ':(exclude)…9d3a0062…memory.md'` + `git add predictions/2027-01-02`），gh-pages `b59de8d6 → ce31f4c0`，ls-remote 核验一致。⚠️ 周六020 赛程主队「里昂」而红彩 matchId 返回「洛里昂 vs 欧塞尔」，疑似主队名截断，按规程不删场次。

## 2027-01-01（11:32 常规触发）— 全链跑通，9 场
- 步骤0：master `d147940b`（3410 行/`变更判定`=3），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/340（备份 `_hist_backup_2027-01-01`），ODDS 回填 41 场；results_data 4341，变更判定 0/0（解析 53 场）；无陈旧 batch。本地 gh-pages 快进 3 个 12-31 数据提交至 e4a5ce47。
- 9 场（周五001–009：澳超1/英冠7/英超1），赔率 9/9；H2H≥3 1/9（001）、排名 0/9；2.5 仅英超 1 联赛（澳超/英冠无 7M 映射）；2.55 体彩 48 项/合计 49。
- 2.6：伤停 28 队（本日无德甲荷甲）；天气步骤3后 7/9（缺城市 沃特福德/雷克斯，005 需留意）；裁判 11 场无当对阵；红彩 9/9 全部有内容（统计 10 项/伤停/分析齐全），missing 空；情报 9/9 场 54 条。
- 步骤3：Platt n=3174；五标记齐（BRIER/KALMAN ON·生效、HEDGE ON·观察）；DRIFT 仍 league_baselines；头条落位 9/9、变更 6 场。
- 步骤4：241680 字符 / 9 卡 / 串关 4 组（方向A 2串1@2.64 34.9%、方向B 2串1@2.54 33.3%、信心A@36.00、信心B@45.50、冷门A@32.10、冷门B@42.00）；1 档：比分精选 6（002/003/005/007/008/009）、大胆档 3（001/004/006）；红线 grep 0；体彩「中国体育彩票」4 处、7M 0；根 index.html 无 data-page-node-id。
- 4.5：复盘 12-31（1 场）：方向 1/1=100%、单点 0/1=0%、双档 0/1=0%、半全 1/1=100%、总进球 0/1=0%、λ偏差 -4.21；前日 -0.93 → 连续两日同号且 >0.2，提示离线重拟合 market_calib/Platt；方向 100% 非 <50%。
- 4.6：93 天，10 旋钮未变（仅 `_meta.tuned_at` 12-31→2027-01-01；pk base 56.98→tuned 57.73 adopt=True、bd 20.75 持平 adopt=False）→ **保持默认**；内容有变已重跑报告并提交 selection_tuning.json。
- 发布：显式暂存（`:(exclude)` 排除 `_calc_engine.py` 与 9d3a0062 记忆；Windows 下 `:!` 语法报错须用 `:(exclude)`），gh-pages `e4a5ce47 → 267065da`，ls-remote 核验一致。

## 2026-12-31（11:32 常规触发）— 全链跑通，1 场
- 步骤0：master `f0cd325d`（3410 行/`变更判定`=3），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/340（备份 `_hist_backup_2026-12-31`），ODDS 4231（回填更新 4157/新增 0），results_data 4332→4340（新增 8）；本地 gh-pages 快进 3 个 12-30 数据提交至 bff1f35f（先备份并移除未跟踪 odds_history/2026-12-22.json 到 `/c/tmp/jinbet_untracked_bak_1231/`）；无陈旧 batch。
- 1 场（周四001 澳超 中央海岸 vs 墨尔本城），赔率 1/1；H2H=1、排名 0/1；2.5 澳超无 7M 映射 → league_data 0 联赛；2.55 体彩 48 项/合计 49。
- 2.6：伤停 28 队（本日无德甲荷甲）；天气步骤3后 1/1；裁判 12 场无当对阵；红彩 1/1 有内容（统计 10 项/伤停 2+4/分析 1+4），missing 空；情报 1/1 场 6 条（懂球帝）。
- 步骤3：Platt n=3174；五标记齐（BRIER/KALMAN ON·生效、HEDGE ON·观察）；DRIFT 仍 league_baselines；1 场全算完，头条落位 1/1。
- 步骤4：112594 字符 / 1 卡 / 串关 0 组（场次不足未生成）；比分精选 1 场（001 头条 1-1，双档 0-1+1-2，±1球 68%）；大胆档 0 场；红线 grep 0；根 index.html 无 data-page-node-id。
- 4.5：复盘 12-30（9 场）：方向 6/9=67%、单点 1/9=11%、双档 1/9=11%、半全 4/9=44%、总进球 3/9=33%、λ偏差 -0.93；前日 -0.61 → 连续两日同号且 >0.2，提示离线重拟合 market_calib/Platt；方向 67% 非 <50%。
- 4.6：`bd_min_total 3→2`（bd 候选 base 20.75→tuned 20.75 adopt=False → 回退默认；pk base 56.98→tuned 57.73 adopt=True，旋钮未变）→ **回退默认参数**，内容有变已重跑报告并提交 selection_tuning.json。
- 发布：显式暂存（排除 `_calc_engine.py` 与另一 automation 记忆、旧 prematch_history 未跟踪文件），gh-pages `bff1f35f → f6448ad8`，ls-remote 核验一致。


## 2026-12-30（11:32 常规触发）— 全链跑通，9 场
- 步骤0：master `27ac614e`（3410 行/`变更判定`=3），两轮 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/340（备份 `_hist_backup_2026-12-30`），ODDS 4229（回填更新 4148/新增 0），results_data 4316→4331（`[变更判定]` 新增 15）；本地 gh-pages 快进 3 个 12-29 数据提交至 880f1707（无阻塞）；无陈旧 batch。
- 9 场（周三001–009：澳超1/英超7/葡超1），赔率 9/9；步骤2 排名 7/9（7M 15 队）、H2H≥3 1/9（001）；2.5 英超/葡超 2 联赛；2.55 体彩 48 项/合计 49（报告「中国体育彩票」4 处，7M 0）。
- 2.6：伤停 28 队（本日无德甲荷甲）；天气步骤3后 8/9（缺城市 埃斯托里，001需留意/002恶劣）；裁判 9 场无当对阵；红彩 9/9 有内容（仅 009 源空），missing 空；情报 9/9 场 54 条。
- 步骤3：Platt n=3174；五标记齐（BRIER/KALMAN ON·生效、HEDGE ON·观察）；DRIFT 仍 league_baselines；动态校准 λ×0.923。
- 步骤4：297804 字符 / 9 卡 / 串关 4 组（方向A 2串1@1.85 47.9%、方向B 2串1@2.22 41.7%、信心A 39.00、信心B 42.25、冷门同信心）；1 档：比分精选 6（002/003/005/006/008/009）、大胆档 3（001/004/007）；红线 grep 0；根 index.html 无 data-page-node-id。
- 4.5：复盘 12-29（16 场）：方向 8/16=50%、单点 1/16=6%、双档 3/16=19%、半全 3/16=19%、总进球 2/16=12%、λ偏差 -0.61；前日 +0.42 → 反号，方向=50% 非 <50%，不触发重拟合。
- 4.6：**采纳新参数**：`bd_min_total 2→3`（bd base 20.33→tuned 23.97 adopt=True，`bd_total_shift=-1`、`bd_gap=1`；pk 未变 56.95→57.71 adopt=True）；已重跑报告并提交 selection_tuning.json。
- 发布：显式暂存（排除 `_calc_engine.py` 与另一 automation 记忆），gh-pages 推送并 ls-remote 核验。

## 2026-12-29（11:32 常规触发）— 全链跑通，16 场
- 步骤0：master `52f3adf1`（较昨日变动，3410 行/`变更判定`=3），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/340（备份 `_hist_backup_2026-12-29`），ODDS 4228（回填更新 4132/新增 0），results_data 4314→4315（`[变更判定]` 新增 1）；无陈旧 batch。本地 gh-pages 快进 3 个 12-28 数据提交（备份并移除未跟踪 odds_history/12-20、results_history/12-21 到 `/c/tmp/jinbet_untracked_bak_1229/`）。
- 16 场（周二001–016：澳超1/英冠11/葡超2/英超2），赔率 16/16；步骤2 排名 2/16（7M 4 队）、H2H≥3 0/16；2.5 英超/葡超 2 联赛；2.55 体彩 48 项/合计 49（报告「中国体育彩票」5 处，7M 0）。
- 2.6：伤停 28 队（本日无德甲荷甲）；天气步骤3后 12/16（缺城市 雷克斯/诺维奇/斯旺西/沃特福德，8 场恶劣/1 需留意）；裁判 8 场无当对阵；红彩 16/16 返回但**仅 001 有内容（统计10项/伤停3+2/分析2+5）**，其余源端全空，无错配、missing 空；情报 16/16 场 96 条。
- 步骤3：Platt n=3174；五标记齐（BRIER/KALMAN ON·生效、HEDGE ON·观察）；DRIFT 仍 league_baselines。
- 步骤4：380748 字节 / 16 卡 / 串关 4 组（方向A 3串1@2.47 26.2%、方向B 3串1@3.84 22.9%、信心A@285.19、信心B@253.94、冷门A@289.57、冷门B@250.09）；1 档：比分精选 6、大胆档 4；红线 grep 0；根 index.html 无 data-page-node-id。
- 4.5：复盘 12-28（4 场）：方向 2/4=50%、单点 1/4=25%、双档 2/4=50%、半全 1/4=25%、总进球 1/4=25%、λ偏差 +0.42；与 12-27 的 +0.81 连续两日同号且 >0.2 → 提示离线重拟合 market_calib/Platt。
- 4.6：91 天，旋钮未变（仅 `_meta.tuned_at` 12-28→12-29；pk base 57.57→tuned 58.34 adopt=True、bd 20.55 持平 adopt=False）→ **保持默认**；内容有变已重跑报告并提交 selection_tuning.json。
- 发布：gh-pages 单提交（显式 add，不用 git add -u，避开 `_calc_engine.py` 与 9d3a0062 记忆），ls-remote 核验。

## 2026-12-27（11:32 常规触发）— 全链跑通，6 场
- 步骤0：master `b6837109`（未变），两轮 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/338（备份 `_hist_backup_2026-12-27`），ODDS 4204（回填更新 4122/新增 0，去重移 1 条反向孪生键），results_data 4288→4305（+17）；无陈旧 batch。
- 6 场（周日001–006：澳超2/英超3/葡超1），赔率 6/6；H2H≥3 0/6、排名 3/6；2.5 英超/葡超 2 联赛；体彩 49 项（报告「中国体育彩票」4 处，7M 0）。
- 2.6：伤停 28 队（本日无德甲荷甲→覆盖 0）；天气首跑取昨日，步骤3后重跑 6/6（005 恶劣）；裁判 14 场无当对阵；红彩 6/6 返回但内容全空，**003 考文垂vs切尔西 matchId 指向 2021 美超北弗吉尼亚联vs海洋城 → 移入 missing，count 5**；情报 6/6 场 36 条（各 6）。
- 步骤3：Platt n=3166；五标记齐（BRIER/KALMAN ON·生效、HEDGE ON·观察）；DRIFT 仍 league_baselines（8.59%）。
- 步骤4：218997 字符 / 6 卡 / 串关 4 组（方向A 2串1@1.85 48.7%、方向B@2.96 33.9%、信心A@42.25、信心B@38.48、冷门A@34.20、冷门B@42.25）；红线 grep 0；根 index.html 无 data-page-node-id。
- 4.5：复盘 12-26（17 场）：方向 5/17=29%、单点 2/17=12%、双档 2/17=12%、半全 4/17=24%、总进球 5/17=29%、λ偏差 +0.81；单日方向<50%且 λ 超阈，前日 12-25 空场无复盘故非连续两日，继续观察。
- 4.6：90 天，10 旋钮未变（仅 `_meta` 刷新：pk base 58.21→58.99 adopt=True、bd 20.78→20.78 adopt=False）→ **保持默认**；内容有变已重跑报告并提交 selection_tuning.json。
- 发布：gh-pages 单提交（显式 add，不用 git add -u，避开 `_calc_engine.py` 与 9d3a0062 记忆），ls-remote 核验。

## 2026-12-26（11:32 常规触发）— 全链跑通，17 场（圣诞假期后首日）
- 步骤0：master `b6837109`（未变，3410 行），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/337 写盘（备份 `_hist_backup_2026-12-26`），ODDS 4204（回填更新 4105/新增 0），`[变更判定]` 0/0（解析 28 场，库内 4288）；去重移除空赔率别名行「2026-12-26_西悉尼_纽喷气机」→ 001 无赔率；无陈旧 batch。
- 17 场（周六001–017：澳超1/英超6/英冠10），赔率 16/17（001 缺）；步骤2 排名 0/17（league_data 在 2.5 前空，正常）、H2H≥3 1/17（017）；步骤2.5 仅英超 1 联赛；2.55 体彩 49 项（报告「中国体育彩票」4 处）。
- 2.6：伤停 28 队（德甲14/荷甲14，本日无德甲荷甲赛事→injur 覆盖 0）；天气首跑取昨日 12-22 3/3，步骤3 后重跑 13/17（缺城市 普雷斯顿/西汉姆联/加的夫城/查尔顿）；裁判 11 场无当对阵命中；红彩 17/17 返回但内容几乎全空，**006（那不勒斯市vs坦帕FC）/013（迈阿密海滩CFvs卡利迈阿密）matchId 指向 2021 美超错配 → 移入 missing，count 15**；情报 17/17 场 102 条。
- 步骤3：Platt n=3151；五项标记齐（BRIER/KALMAN ON·生效、HEDGE ON·观察）；头条口径覆盖 16/17、变更 11 场；DRIFT 仍 league_baselines（8.56%：亚冠精英108%/日联赛杯80%/德乙50%）。
- 步骤4：312195 字符 / 17 卡 / 串关 4 组（方向A 3串1@2.89 30.6%、方向B 3串1@4.54 28.4%、信心A@274.62、信心B@370.50、冷门A@259.35、冷门B@422.50）；红线 grep 0；根 index.html 无 data-page-node-id。
- 4.5：`gen_review.py --date 2026-12-25` → 无快照跳过（12-25 无报告），无复盘三指标、无 review html。
- 4.6：89 天，10 旋钮未变（仅 `_meta.tuned_at` 12-22→12-26；pk base 58.19→tuned 58.98 adopt=True、bd 21.01→21.01 adopt=False）→ **保持默认**；内容有变已重跑报告并提交 selection_tuning.json。
- 发布：gh-pages 单提交（显式 add，不用 git add -u，避开 `_calc_engine.py` 与 9d3a0062 记忆），ls-remote 核验。

## 2026-12-25（11:32 常规触发）— **今日无赛事（0 场）**，圣诞假期，仅步骤0数据刷新
- 步骤0：master 正本 SHA `b6837109`（同昨日，未变；3410 行/`变更判定`=3），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/336 写盘（备份 `_hist_backup_2026-12-25`），ODDS 4190（回填更新 4105/新增 0），`[变更判定]` 新增赛果 0/更新 0（解析 49 场，库内 4288 条）；无陈旧 `_data_batch*.json`。
- 步骤1 提取 0 场 → 按规则提前结束（跳过 2/2.5/2.6/3/4/4.6）。核实：根 index.html SCHEDULE 日期键为 12-20/21/22/26/27，无 12-25；与前日 12-24 无赛事一致（圣诞假期）。下一次有赛日为 12-26。
- 4.5：`gen_review.py --date 2026-12-24` → 打印「无快照」跳过（12-24 无报告）；无复盘三指标。
- 0 场后 `git checkout -- scripts/matches_data.json` 还原。
- 提交：仅步骤0数据刷新（index.html/odds_data.json/odds_history 12-11~12-13+index/results_history index）+ 本记忆，**不用 `git add -u`**（避开 `_calc_engine.py` 与另一 automation `9d3a0062` 记忆）；push gh-pages，ls-remote 核验。根 index.html 无 `data-page-node-id`（未 checkout）。

## 2026-12-24（11:32 常规触发）— **今日无赛事（0 场）**，无复盘可补，仅步骤0数据刷新
- 步骤0：master 正本 SHA `b6837109`（`git show <SHA>:update_odds_net.py`，3410 行/`变更判定`=3），两轮顺序 `--no-push` → `--no-push --results-only`；`[DEDUP-ALIGN]` 235/335 写盘（备份 `_hist_backup_2026-12-24`），ODDS 4182（回填更新 4105/新增 0），`[变更判定]` 新增赛果 0/更新 0（解析 58 场，库内 4288 条）；无陈旧 `_data_batch*.json`。
- 步骤1 提取 0 场 → 按规则提前结束（跳过 2/2.5/2.6/3/4/4.6）。核实：根 index.html SCHEDULE 有 `2026-12-26`（13 处）但无 12-24/25 键；体彩竞彩计算器 API（网络恢复可用）`matchInfoList` 仅 `2026-12-26` 6 场、无 12-24 → 双源证圣诞假期无在售赛事。
- 4.5：`gen_review.py --date 2026-12-23` → 打印「无快照」跳过（12-23 无报告）；无复盘三指标。
- 0 场后 `git checkout -- scripts/matches_data.json` 还原（防 0 场状态入库）。
- 提交：仅步骤0数据刷新（index.html/odds_data.json/odds_history 12-13~12-15+index.json/results_history/index.json）+ 本记忆，**不用 `git add -u`**（避开 `_calc_engine.py` 与另一 automation 记忆）；push gh-pages，ls-remote 核验。根 index.html 无 `data-page-node-id`（未 checkout）。下一次有赛日为 12-26。

## 2026-12-23（11:32 常规触发）— **今日无赛事（0 场）**，仅补 12-22 复盘 + 赛果数据
- 步骤0：master `b6837109`，`[DEDUP-ALIGN]` 235/334 写盘（备份 `_hist_backup_2026-12-23`），ODDS 4176（回填更新 4105/新增 0），results_data 4285→4288（`[变更判定]` 新增赛果 3 条，解析 63 场）；无陈旧 batch。
- 本地 gh-pages `b7f171f4` 落后云端 3 个 12-22 数据提交 → 备份未跟踪 `odds_history/2026-12-14.json`、`results_history/2026-12-15.json` 到 `/c/tmp/jinbet_untracked_bak_1223/` 后 ff 到 `26aea76d`。
- **步骤1 提取 0 场** → 按规则提前结束（跳过 2/2.5/2.6/3/4/4.6）。核实：根 index.html SCHEDULE 日期键止于 `2026-12-22`（3 场）；步骤0 体彩赛果 API 12-14~12-24 区间 79 场均无 12-23；results_data 最新日 12-22。沙箱内 curl/urllib DNS 不通（getaddrinfo failed），未做外部站点二次核验。
- 例外：仍跑 4.5 `gen_review.py --date 2026-12-22`（3 场全有赛果）→ `predictions/2026-12-23/review_2026-12-22.html`（红线 grep 0）。方向 2/3=67%、单点 0/3=0%、双档 0/3=0%、半全 1/3=33%（双档 33%）、总进球 1/3=33%、至少一项 2/3=67%、λ偏差 **-0.80**；失手：002 国际米兰vs拉齐奥 预测主胜实际客胜。前日 -1.59 → 连续两日同号且 |·|>0.2 → 提示离线重拟合 market_calib/Platt。
- 0 场后 `git checkout -- scripts/matches_data.json` 还原（防 0 场状态入库）。
- 提交 `da6317bb`（复盘 + 步骤0 数据刷新：index.html/odds_data/results_data/odds_history/results_history；**未用 git add -u**，避开 `_calc_engine.py` 与另一 automation 记忆）→ push gh-pages `26aea76d→da6317bb`，ls-remote 核验一致。未跑 4.6（无报告、参数无消费方）。根 index.html 无 `data-page-node-id`。

## 2026-12-22（11:32 常规触发）— 全链跑通，3 场
- 3 场（葡超2/意超杯1），赔率 3/3，H2H<3 全 3 场 B✗；串关 2 组（方向 A 2串1 @1.59 66.6%；信心/冷门 A 2-0×2-0 @35.96）。
- 步骤0：master `620c2fe3`，`[DEDUP-ALIGN]` 235/333；赛果 4285（新增 4，解析 62 场）；无陈旧 batch。gh-pages 本地落后 2 个数据提交 → 备份未跟踪 odds_history/2026-12-13.json、results_history/2026-12-14.json 到 /c/tmp/ 后 ff 到 `cb689ea9`。
- 链路：Platt n=3115，5 标记齐（HEDGE ON·观察）；头条 3/3 落位、变更 0；DRIFT 仍 league_baselines。天气步骤3后取 3/3。
- 复盘 12-21（5 场）：方向 3/5=60%、单点 0/5=0%、双档 1/5=20%、半全 2/5=40%（双档 60%）、总进球 1/5=20%、λ偏差 -1.59；与昨日 -0.41 连续两日同号且均超 0.2 → 提示离线重拟合 market_calib/Platt。
- 4.6：89 天，10 旋钮未变（仅 _meta.tuned_at 刷新）→ 保持默认；已重跑报告并提交 selection_tuning.json。
- 红彩 3/3 返回但内容全空（统计/伤停/分析 0）；情报 3/3 场 18 条（各 6）；体彩榜 49 项；体彩「中国体育彩票」2 处，7M 仅出现在意超杯无榜说明句。
- 发布：gh-pages 单提交，ls-remote 核验；红线 grep 报告/复盘均 0；根 index.html 无 data-page-node-id。⚠️ 001「布拉迪斯」疑为布拉加队名归一/截断（同 10-19），不删场次。本地 `_calc_engine.py` 未提交改动与另一 automation 记忆保持未提交。

## 2026-12-21（11:32 常规触发）— 全链跑通，5 场
- 5 场（澳超1/葡超2/英超1/西甲1），赔率 5/5，H2H≥3 0/5，排名 2/5，冷启动 B✗ 全场 → 1 档：比分精选 5、大胆档 0；串关 2 组（方向 A / 信心 A，冷门 A 复用）。
- 步骤0：master `cf1dec8d`，`[DEDUP-ALIGN]` 235/332；赛果 4265→4280（+15），ODDS 回填更新 4097 条；赛果/赔率去重移除 1 条空赔率别名行。
- 链路：Platt n=3114，5 标记齐全（BRIER_OPT ON·生效，HEDGE ON·观察）；头条口径变更 4 场；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%）。
- 复盘 12-20（15 场）：方向 9/15=60%、单点 2/15=13%、双档 5/15=33%、半全 8/15=53%（双档 60%）、总进球 3/15=20%、λ偏差 -0.41。近 10 日方向 55/112=49.1%（略低于 50%），单点 8.0% 偏低；未擅自重拟合，回复提示。
- 4.6：89 天，10 旋钮未变（保持当前参数，仅 _meta 刷新：pk 58.19→58.98 adopt=True、bd 21.01 adopt=False），已重跑报告并提交 `selection_tuning.json`。
- 红彩：5/5 返回但 001 matchId 错配（2021 巴地区尤文图斯SC vs 塞卡西亚斯）→ 移入 missing，保留 4 场但源返回全空（统计/伤停/分析均 0）。情报：5/5 场 30 条。
- 天气：步骤2.6 首跑取到昨日（12-20 15/15）；步骤3 后重跑得 2026-12-21 **4/5**（缺城市映射 里莫→未补；003/004 恶劣）。裁判 20 场无当日对阵命中。体彩榜 49 项（第五节「中国体育彩票」5 处，7M 0 处）。
- 发布：gh-pages `1a5ec6be → 5c3cb8f1`（ls-remote 核验；rebase 冲突 index.html/odds_data.json/results_data.json 全取本地新值；未跟踪 odds_history/2026-12-12.json、results_history/2026-12-13.json 挡 rebase 已移 `/c/tmp/jinbet_untracked_bak_1221/`）。红线 grep 报告/复盘均 0；根 index.html 无 data-page-node-id（未 checkout）。
- master 无脚本改动未同步；本地 `_calc_engine.py` 7 行未提交改动（先存后恢复）与另一 automation `9d3a0062` 记忆保持未提交。

## 2026-11-09（12:00 常规触发）— **今日无赛事（首次遇空场日）**，仅补 11-08 复盘
- 步骤0 正常：`[DEDUP-ALIGN]` 235/291（赛果 3826 本轮 0 新增 / ODDS 3719 回填 0 新增）；无陈旧 batch；master HEAD `a7c97df1`（update_odds_net.py 3410 行、`变更判定`=3）。
- **步骤1 提取 0 场** → 按规则提前结束，跳过步骤 2/2.5/2.6/3/4/4.6 与 matlas 全环节。
- 空场成因已双重核实：① 根 index.html 重建后的 SCHEDULE 只有 `2026-11-10`（英锦标赛 2 场）与 `2026-11-11`（5 场），**无 `2026-11-09` 键**；② 网易 `matchList/1?days=` 当日列表 11 场全为 `周日xxx` 且 `status=完`（勒芒vs摩纳哥等凌晨完赛），无任何 `周一` 编号未开赛赛事 → 国际比赛日（11-09~11-17 窗口）俱乐部停摆，与 11-10/11-11 仅剩英锦标赛的极薄赛程一致。
- 例外处理：**仍单独跑 4.5 补昨日复盘**（`gen_review.py --date 2026-11-08`，30 场全命中赛果）→ `predictions/2026-11-09/review_2026-11-08.html`（18K、零 href、自包含）。方向 17/30=57%、单点 8/30=27%、双档 5/30=17%、半全 9/30=30%、总进球 7/30=23%、**λ偏差 +0.08**、至少一项 19/30=63%。
- 只提交该复盘单文件（`0185a668`，gh-pages `ade6a632→0185a668`）；**未提交**步骤0 的 index.html/odds_data 重写（2.2 万行纯序列化噪声，0 新增）与 0 场 matches_data.json（已 `git checkout --` 还原 11-08 30 场状态）。线上 review 首查 404 → 约 40s 后 200（Pages 构建滞后）。
- 未跑 4.6：当日无报告，参数无消费方；`_optimize_selection.py` 无损坏，明日正常执行即可。
- 新坑：`_local_prepare.py` 在 0 场时会**覆盖** `scripts/matches_data.json` 为 `{today,0场}`（该文件被跟踪）→ 空场日须 `git checkout -- scripts/matches_data.json` 还原，否则会把「0 场」状态带进后续环节/提交。
- 明日（11-10）赛程仅 2 场英锦标赛（周二001 伯顿vs诺茨郡、周二002 布罗姆利vs米尔顿），11-11 起恢复 5 场。

## 2026-10-24（14:00 常规流水线 + matlas 同步）— jinbet 全链跑通 30 场；matlas 发布被拦
**结果**：jinbet 全链跑通，**30 场**（周六001–030：韩职2/日职2/澳超1/英超4/英冠1/西甲4/意甲4/德甲6/挪超1/荷甲1/葡超2/法甲1/巴甲1；赔率 29/30，005 无赔率但非冷启动、无别名行）→ **3 档**：比分精选 18、大胆档 12；串关 9 行（方向·信心·冷门 各 A/B/C）。gh-pages `ac3726d9`（ls-remote 核验）。master 未动（842483b，无脚本改动）。**matlas 未发布**（详见下）。
- **rebase 收口**：本地 4 提交（伤停补充源/盘口时序/赛果补录）与云端 3 个 10-23「data: 自动更新赔率+赛果」分叉 → `rebase --no-fork-point 37b4684`；仅 `index.html` 冲突（`--theirs`，步骤0 重建）。**早间 08:00 赛果补录推送失败留下的本地领先提交至此入库。**
- 步骤0 `[DEDUP-ALIGN]` 235/275；ODDS 3499（更新 3363）/ results_data 3546（新增 0）；去重移除 1 条空赔率别名行「2026-10-24 墨胜利_墨尔本城」。
- 步骤2 排名 **17/30**（前日 league_data 缓存直接命中）；步骤2.5 7M **10 联赛**（澳超/英冠/韩职无映射）+ 腾讯 6 榜；**Fox 406 全失败**（保留原文件）。
- 步骤2.6 伤停 29 队；天气仍取到昨日（时序已知，报告内重取 19/30）；裁判 25 场（与今日无交集）。
- 步骤3 Platt n=**2399**；标记齐全（BRIER/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察）；头条覆盖 29/30、变更 18 场；DRIFT 连续第 **33** 日 league_baselines 漂移。
- 步骤4.5 复盘 10-23（12 场）：方向 **42%**、单点 8%、双档 25%、λ偏差 **-0.19** → 符号翻转，前两日 +0.31/+0.25 的连击中断，不触发重拟合。
- 步骤4.6 **保持默认**（10 旋钮逐字一致，仅 `_meta`：days 39、pk base 58.72→tuned 59.49、bd 24.87→35.00、holdout 22.31→40.77）→ 内容有变，已重跑报告 + 提交。
- 根 index.html 无 `data-page-node-id`；报告/复盘红线 grep 均 0；线上报告/复盘/索引/selection_tuning 破缓存全 200。
- **matlas 阻断**：`_fetch_injuries_extra`(1 队/1 条/1 场军情)、`_fetch_odds_ticks`(73 场/新增 57 点)、`_fetch_match_times`(84 场) 均成功；`import_jinbet.py` 30 场（45 交易日/641 场/赛果 606）；`build.py --strict` 通过（1161 文件、红线 0）；**`publish.sh` 被「main 工作区必须干净」拦下** —— import 刷新 25 个 `data/days/*.json` + 新增今日文件，且该刷新**有损**（10-23 `injuries` 11/12→0/12、`extras.form_net`/`weather` 丢失）→ 依约束不提交 main、不改源码，站点仍为 `5a79f1b4`（10-23 19:02）。

## 2026-10-23（14:00 常规流水线 + matlas 同步）— 全链跑通，12 场
**结果**：全链跑通，**12 场**（周五001–012，澳超/德乙/瑞超/荷甲/荷乙/德甲/意甲/法甲/英超/英冠/西甲/葡超 各 1；赔率 12/12，无冷启动、无别名行）→ **1 档**：比分精选 6 场、大胆档 4 场；串关 4 组。gh-pages 单提交 `26cec68 → 36eebb8`（ls-remote 核验）。master 未动（`ff96f6b`，本日无脚本改动）。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/274 写盘）；无陈旧 batch；ODDS 3472（回填更新 3351、新增 0）/ results_data 3534（本次无赛果更新）。正本取 `git fetch origin master` 后的 `FETCH_HEAD`（本地 master ref 不可信）。
- 步骤2：H2H≥3 0/12、近期 12/12、主客场 12/12、排名 0/12、新闻 0/12；步骤2.5 **7M 9 联赛**（澳超/德乙/英冠无映射）+ 腾讯 6 榜 + Fox 2 榜刷新。
- 步骤2.6 伤停 30 队（德甲16/荷甲14）；**天气脚本读 `_calc_result.json` 的 today → 步骤2.6 阶段跑必取到昨日**（本次先后得 10-22/10-23 两版），`_gen_report._ensure_side_data` 重取后为今日 4/12；裁判 28 场（与今日对阵无交集，属正常）。
- 步骤3 Platt n=**2370**；链路标记齐全（BRIER_OPT/KALMAN/CLV/DRIFT ON·生效，HEDGE ON·观察）；12 场全算完；开赛时间 12/12 渲染（001 → 17:00，其余次日 00:30~03:45）。
- 步骤4.5 复盘 **10-22（13 场，赛果 13）**：方向 **6/13=46%**、单点 1/13=8%、双档 1/13=8%、至少一项 7/13=54%、λ偏差 **+0.25**。⚠️ 与 10-21 的 +0.31 **连续两日同号且均 >0.2** → 已在回复提示离线重拟合 market_calib/Platt；近 10 日方向 86/146=58.9% 正常，单点 9.6%/双档 18.5%/±1球 54.1% 低于长期。
- 步骤4.6 **保持默认**：10 旋钮逐字一致，仅 `_meta` 刷新（days 37→38、pk 58.38→59.21、bd 25.53→34.47、holdout 24.17→39.58）→ 内容有变，已重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **32** 日 `league_baselines` 漂移（亚冠精英 68.91% / 德乙 50.0% / 日联赛杯 50.0%，变化率 6.14%）。
- 根 index.html 无 `data-page-node-id`（未 checkout）；报告与复盘页红线 grep 均 0；索引页插 10-23 行（12 场 / 12 联赛各 1）。线上报告/复盘/索引/selection_tuning 破缓存全 200。
- **matlas**：导入 10-23 **12 场**（共 44 交易日 / 611 场 / 赛果 594）；`build.py --strict` 通过（红线 0 违规、1129 文件）；`publish.sh` 推 gh-pages `ace17288 → 48e7aac0`。⚠️ main 在我作业期间被**并发会话**提交 `0f1201d7`（数据统计洞察改版）并已推云端 —— 非本流水线所为，publish.sh 因此才通过「main 工作区必须干净」前置校验。

## 2026-10-21（14:00 常规流水线）— 全链跑通，13 场（同日第二次跑）
**结果**：全链跑通，**13 场**（周三001–013：欧冠 x8 / 日职 x2 / 日乙 x1 / 西甲 x1 / 解放者杯 x1；赔率 13/13，含 1 场比分盘反推 1X2；无冷启动、无别名行）→ **1 档**：比分精选 6 场、大胆档 4 场；串关 4 组（方向 A/B、信心 A/B、冷门 A/B）。gh-pages 单提交 `ca63a9f → c7f4c97`（ls-remote 核验）。master 未动（`41a91e2`，无脚本改动）。
- **同日上午已有作业**：`2cc5d4b` 首版报告 + `7a1dbf1` 前日回顾补可信度/概率列 + `ca63a9f` chore。本次按常规全链重跑覆盖同两文件，**验证「上次概率」列 14 处仍在、六个小节未回退** → 同日二次跑安全，不必 reset。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/272 写盘，备份 `_hist_backup_2026-10-21`）；无陈旧 batch；ODDS 3421（更新 3326、新增 0）/ results_data 3508。ODDS 去重移除 1 条空赔率别名行（2026-10-22 萨迪纳摩_奈梅亨）。
- 步骤2：H2H≥3 **0/13**、近期 13/13、主客场 12/13、排名 3/13（7M 7 队）、新闻 13/13；步骤2.5 三联赛命中（日乙 347 / 日职 102 / 西甲 85），欧冠/解放者杯无 7M 映射（第七节部分 UNAVAILABLE，正常）。
- 步骤3 Platt n=**2349**；链路标记齐全（MARKET_BLEND_PROB / SCORE_ALIGN / BRIER_OPT / KALMAN / CLV / DRIFT ON·生效，HEDGE ON·观察）；13 场全算完；头条落位 13/13、比分盘覆盖 13/13、相对旧口径变更 7 场；快照 headline 与 top_scores[0] 跨象限 8 场（设计允许）。
- 步骤4.5 复盘 **10-20（10 场，赛果 10）**：方向 **6/10=60%**、单点 0/10=0%、双档 **3/10=30%**、至少一项 8/10=80%、λ偏差 **-0.52**。近 10 日累计 λ偏差 **-0.22**（连续三日同号 -0.43/-0.38/-0.52）→ **已在回复提示离线重拟合 market_calib/Platt**；方向近 10 日 100/161=62.1% 正常。
- 步骤4.6 **保持默认**：本次输出与磁盘/入库版本**逐字节一致**（10 旋钮 caps[2.6,3.0,3.0] / degen 0.9 / bd_mt 2 / bd_gap 1 / bd_excl 1 / shift 0 / lean engine；`_meta` days=36、tuned_at 10-21、pk base 58.61→tuned 59.44、bd base 23.89→tuned 34.44、holdout 15.0→33.75）→ `git status` 空、无需提交、报告不必为参数重跑。**注意**：早间作业已把当日调参结果入库，勿因 diff 为空而误判脚本没跑。
- DRIFT_MONITOR 连续第 **30** 日 `league_baselines` 漂移（亚冠精英 68.91% / 德乙 50.0% / 日联赛杯 50.0%，均值变化率 6.11%）；global_goals PSI=0.0008 / home_away_ratio PSI=0.0355 稳定。
- 根 index.html 无 `data-page-node-id`（未 checkout）；报告与复盘页红线 grep 均 0；`predictions/index.html` 早间索引行数值与今日一致（13 场 / 欧冠 x8 + 日职 x2 + 日乙 x1 + 西甲 x1 + 解放者杯 x1），未改。
- 线上核验：报告/复盘/索引/selection_tuning 破缓存全 200，线上页 13 场卡片与本地一致。

## 2026-10-20（14:00 常规流水线）— 全链跑通，10 场
**结果**：全链跑通，**10 场**（周二001–010：欧冠 x9 / 英冠 x1；赔率 10/10；无冷启动、无别名行）→ **1 档**：比分精选 6 场、大胆档 4 场；串关 4 组（方向 A/B、信心 A/B、冷门 A/B）。gh-pages 单提交 `8f82b76 → 70013b1`（ls-remote 核验）。master 未动（`0e0f64a`，无脚本改动）。
- **纯快进**：本地 HEAD `d955d38` 是云端 `8f82b76` 的祖先（云端 3 个 10-19 数据提交）→ `git merge --ff-only`。阻塞：未跟踪 `odds_history/2026-10-11.json`、`results_history/2026-10-12.json` 被入站提交新增 → 备份 `_backup_20261020/pre_merge/` 后 `rm` 再合并。
- ❗**新踩坑**：`git show master:update_odds_net.py > update_odds_net.py` 在本地 master 对象未 fetch 时报 fatal，但**重定向已把目标截成 0 字节**。正解：先 `git fetch origin master`，再 `git show origin/master:路径`；恢复后与 master 逐字节一致。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/271 写盘，备份 `_hist_backup_2026-10-20`）；无陈旧 batch；ODDS 3409（更新 3317、新增 0）/ results_data 3498。
- 步骤2：H2H≥3 0/10、近期 10/10、主客场 10/10、排名 0/10、新闻 0/10；步骤2.5 **欧冠/英冠均无 7M 映射** → league_data 0 联赛（正常，第七节 UNAVAILABLE）。
- 步骤3 Platt n=**2336**；链路标记齐全（MARKET_BLEND_PROB / SCORE_ALIGN / BRIER_OPT / KALMAN / CLV / DRIFT ON·生效，HEDGE ON·观察）；10 场全算完；首选落位 10/10、快照 vs `_calc_result` 逐场 10/10 一致（003 头条 1:0 与 top_scores[0] 1:1 跨象限属设计）。
- 步骤4.5 复盘 **10-19（8 场，赛果 8）**：方向 **6/8=75%**、单点 1/8=12%、双档 2/8=25%、至少一项 7/8=88%、λ偏差 **-0.38**。近 10 日累计 λ 偏差 **-0.21**（超 0.2 阈，连续两日同号 -0.43/-0.38）→ **已在回复提示离线重拟合 market_calib/Platt**；方向 10 日 97/157=61.8% 正常。
- 步骤4.6 **保持默认**：10 旋钮与上一版逐字一致（caps[2.6,3.0,3.0] / degen 0.9 / bd_mt 2 / bd_gap 1 / bd_excl 1 / shift 0 / lean engine）；仅 `_meta` 刷新（days 34→35、tuned_at 10-20、pk 58.57→59.43、bd 24.57→35.43、holdout 16.36→36.82）。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **29** 日 `league_baselines` 漂移。
- 根 index.html 无 `data-page-node-id`（未 checkout）；报告与复盘页红线 grep 均 0；索引页插入 10-20 行（10 场 / 欧冠 x9 + 英冠 x1）。
- 线上核验：报告/复盘/索引/selection_tuning 破缓存全 200。

## 2026-10-19（14:00 常规流水线）— 全链跑通，8 场
**结果**：全链跑通，**8 场**（周一001–008：意甲2 / 瑞超1 / 法乙1 / 英超1 / 西甲1 / 葡超1 / 巴甲1；赔率 8/8；无冷启动、无别名行）→ **1 档**：比分精选 6 场、大胆档 2 场（两榜互斥，8−6=2）；串关 3 组（方向 A / 信心 A / 冷门 A·B）。gh-pages 单提交（ls-remote 核验）。master 未动（无脚本改动，云端 `3900af3`）。
- **纯快进**：本地 HEAD `53a88b4`（「让球盘选取改为概率优先(V3.5)」，已入库）是云端 `a5e125d` 的祖先 → `git merge --ff-only`，无阻塞文件。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/270 写盘，备份 `_hist_backup_2026-10-19`）；无陈旧 batch；ODDS 3386（更新 3309、新增 0）/ results_data 3490。
- 步骤2：H2H≥3 0/8、近期 8/8、主客场 8/8、排名 5/8（7M 10 队）、新闻 0/8；步骤2.5 **七联赛全命中**（巴甲160/意甲34/法乙171/瑞超103/英超92/葡超88/西甲85）。
- 步骤3 Platt n=**2326**；链路标记齐全（MARKET_BLEND_PROB/SCORE_ALIGN/BRIER_OPT/KALMAN/CLV/DRIFT ON·生效，HEDGE ON·观察）；8 场全算完；首选 8/8 落位、相对旧口径变更 2 场。
- 步骤4.5 复盘 **10-18（25 场，赛果 25）**：方向 **18/25=72%**、单点 3/25=12%、双档 6/25=24%、至少一项 19/25=76%、λ偏差 **-0.43**（单日超阈；10-05~10-18 累计 -0.12 仍在阈内 → 不触发重拟合，继续观察）。
- 步骤4.6 **保持默认**：10 旋钮与上一版逐字一致（caps[2.6,3.0,3.0] / degen 0.9 / bd_mt 2 / bd_gap 1 / bd_excl 1 / shift 0 / lean engine）；仅 `_meta` 刷新（days 33→34、tuned_at 10-19、pk 58.53→59.41、bd 25.29→34.41、holdout 21.36→35.45）。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **28** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）。
- 根 index.html 无 `data-page-node-id`（未 checkout）；报告与复盘页红线 grep 均 0；索引页插入 10-19 行（8 场 / 7 联赛）。
- ⚠️ 上游疑点：周一007「布拉迪斯 vs 吉维森特」归入葡超且无排名 → 疑似联赛归属/队名截断问题，按规程不删场次，回复中提示。

## 2026-10-18（14:00 第二跑）— 全链跑通，25 场（覆盖上午版）
**结果**：全链跑通，**25 场**（同上午：日职1 / 韩职2 / 荷甲2 / 意甲4 / 西甲4 / 瑞超1 / 芬超1 / 挪超1 / 英超3 / 法甲3 / 德甲2 / 巴甲1；赔率 25/25，含 1 场比分盘反推 1X2；无冷启动、无别名行）→ **2 档**：比分精选 12 场（6×2）、大胆档 8 场（4×2）；串关 5 组（方向 A/B/C + 信心 A/B/C + 冷门 A/B = HTML 8 行）。gh-pages 单提交（ls-remote 核验）。master 未动（无脚本改动，云端 `39071d1`）。
- 并发处置：云端 `e9716b2`=本自动化 09:12 提交；本地另有 Trae Bot 12:50 未推提交 `33f9825`（只改 odds_data + predictions 当日两文件，无 root `_` 脚本）→ `tag backup_20261018_1400_pre` + `reset --hard e9716b2` 后重跑。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/269 写盘，备份 `_hist_backup_2026-10-18`）；无陈旧 batch；ODDS 3386（回填更新 3285、新增 0）/ results_data 3465。
- 步骤2 与上午差异：排名 **20/25（7M 41 队）**、新闻 **25/25**（上午均 0/25）→ **同日第二次跑时 league_data 已为 11 联赛，排名/新闻直接命中；首次跑因 2 在 2.5 之前故为 0，属既定顺序非 bug**。步骤2.5 11 联赛（韩职无 7M 映射）。
- 步骤3 Platt n=2318，链路标记齐全；快照/calc 首选 25/25 一致。
- 步骤4.5 **无复盘**（10-17 无 pred_snapshot）；步骤4.6 **零变化**（10 旋钮与 `_meta` 与上午版逐字节一致，optimizer 的 adopt=True 为已采纳值再确认）→ 未重跑报告、selection_tuning.json 不提交。
- DRIFT_MONITOR 连续第 27 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）。
- 根 index.html 无 `data-page-node-id`（未 checkout）；报告红线 grep 0；predictions/index.html 上午行（25 场 / 12 联赛）与今日数据一致，无需改。
- ⚠️ 上游数据异常：周日017 里昂vs摩纳哥 与 周日023 里昂vs尼斯 同日同队（matchId 5484635/5484636 独立）→ 按规程不删场次，回复中提示。

## 2026-10-18（09:09 常规流水线）— 全链跑通，25 场
**结果**：全链跑通，**25 场**（周日001–025：日职1 / 韩职2 / 荷甲2 / 意甲4 / 西甲4 / 瑞超1 / 芬超1 / 挪超1 / 英超3 / 法甲3 / 德甲2 / 巴甲1；赔率 25/25，含 1 场比分盘反推 1X2；**无冷启动、无别名行**）→ 非冷启动 25 场 → **2 档**：比分精选 12 场（6×2）、大胆档 8 场（4×2）；串关 5 组（方向 A/B/C + 信心 A/B）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `39071d1`）。
- **纯快进**：本地 HEAD `6d7c14f`（10-15 报告）落后云端 `b19918b` 9 个数据提交 → `git merge --ff-only`。唯一阻塞：未跟踪 `odds_history/2026-10-07.json`、`results_history/2026-10-08.json` 被入站提交新增 → 备份 `_backup_20261018/pre_merge/` 后 `rm` 再合并成功。
- 步骤0 `[DEDUP-ALIGN]` 生效（6 行明细 + 汇总，235/269 写盘，备份 `_hist_backup_2026-10-18`，仅在 `--results-only` 那轮打印）；无陈旧 batch；ODDS 3386 / results_data 3464（回填更新 3284、新增 0）。
- 步骤2：H2H≥3 0/25、近期 25/25、主客场 25/25、排名 0/25、新闻 0/25；步骤2.5 取到 **11 联赛**（仅韩职无 7M 映射）。
- 步骤3 链路标记齐全：Platt n=**2318**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。25 场全算完（无冷启动）；快照/`_calc_result` 首选比分逐场 **25/25 一致**。
- 步骤4.5 **无复盘**：`predictions/2026-10-17/pred_snapshot.json` 缺失（10-16、10-17 两日均未生成报告）→ 打印「无快照」跳过，本次无复盘三指标可报。
- 步骤4.6 **保持默认**：10 个旋钮与上一版**完全一致**（pk_lambda_caps[2.6,3.0,3.0] / pk_degen_down=0.9 / bd_min_total=2 / bd_gap=1 / bd_exclusive=1 / bd_total_shift=0 / bd_lean_src='engine'）；仅 `_meta` 刷新（days 32→33、tuned_at 10-18、pk base 58.18→tuned 59.09、bd base 23.94→tuned 33.33、holdout 15.0→29.09）。optimizer 打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **27** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）；global_goals PSI=0.0005 / home_away_ratio PSI=0.0352 均稳定 → 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0。predictions/index.html 插入 10-18 行（25 场 / 12 联赛）。

## 2026-10-15（14:00 常规流水线）— 全链跑通，14 场
**结果**：全链跑通，**14 场**（周四001–014：欧罗巴 x10 / 欧协联 x2 / 沙职 x1 / 解放者杯 x1；赔率 13/14，**007 沙职缺赔率但非冷启动**；**无冷启动**、无别名行）→ 非冷启动 14 场 → **1 档**：比分精选 6 场（014/011/002/006/010/008）、大胆档 4 场（005/009/012/007）；串关 4 组（方向 A/B + 信心 A/B + 冷门 A/B）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `661a79e`）。
- **纯快进，单处阻塞**：本地 HEAD `0a8b25a`（昨日报告）是云端 `00671be` 的祖先 → `git merge --ff-only 00671be`。唯一阻塞：未跟踪 `odds_history/2026-10-06.json` 与 `results_history/2026-10-07.json` 被入站提交新增 → 备份 `_backup_20261015/pre_merge/` 后 `rm` 再合并成功（无脚本丢失、无需 reset）。
- 步骤0 `[DEDUP-ALIGN]` 生效（4 条明细 + 汇总，235/266 写盘，备份 `_hist_backup_2026-10-15`，仅在 `--results-only` 那轮打印）；无陈旧 batch；ODDS 3323 / results_data 3411（回填更新 3235、新增 0）。
- 步骤2：H2H≥3 0/14、近期 14/14、主客场 14/14、排名 0/14、新闻 0/14；步骤2.5 **四联赛（欧罗巴/欧协联/沙职/解放者杯）均无 7M 映射** → league_data 0 联赛（正常，第七节 UNAVAILABLE）。
- 步骤3 链路标记齐全：Platt n=**2251**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。14 场全算完（无冷启动）；快照/`_calc_result` 首选比分逐场 **14/14 一致**。
- 步骤4.5 复盘 **10-14（14 场，赛果 14）**：方向 **9/14=64%**、单点 0/14=0%、双档 2/14=14%、至少一项 9/14=64%、λ偏差 **-0.83**（10-13 为 +0.17 → **反号**，非连续同向 → 不触发重拟合）。
- 步骤4.6 **采纳新参数**：`pk_lambda_caps[2] 3.2→3.0`（pk base 58.12→tuned 58.75 = **+0.63pp ≥ 0.3pp 门槛 → 真采纳**）；bd 旋钮未变（bd_total_shift=0 / bd_min_total=2 / bd_gap=1 / bd_exclusive=1 / bd_lean_src='engine'）；仅 `_meta` 刷新（days 31→32、tuned_at 10-15、pk base/tuned 58.12/58.75、bd base 24.69→tuned 32.66、holdout 16.5→26.5）。optimizer 打 adopt=True。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **24** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）；global_goals PSI=0.0004 / home_away_ratio PSI=0.0334 均稳定 → 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-15 行（14 场 / 4 联赛）。

## 2026-10-14（14:00 常规流水线）— 全链跑通，14 场
**结果**：全链跑通，**14 场**（周三001 亚冠乙 / 002–003 亚冠精英 / 004 日联赛杯 / 005·006·008–012 欧冠 x7 / 007 英冠 / 013 解放者杯 / 014 美职；赔率 14/14；**无冷启动、无别名行**）→ 非冷启动 14 场 → **1 档**：比分精选 6 场、大胆档 4 场；串关 4 组（方向 A/B + 信心 A/B + 冷门 A/B）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `7d6f9fa`，仅 3 个 10-13 数据提交）。
- **纯快进，单处阻塞**：本地 HEAD `db974a6`（昨日报告）是云端 `a64c034` 的祖先 → `git merge --ff-only a64c034`。唯一阻塞：未跟踪 `results_history/2026-10-06.json` 被入站提交新增 → 备份 `_backup_20261014/pre_merge/results_history/` 后 `rm` 再合并成功（无脚本丢失、无需 reset）。
- 步骤0 `[DEDUP-ALIGN]` 生效（4 条明细 + 汇总，235/265 写盘，备份 `_hist_backup_2026-10-14`，仅在 `--results-only` 那轮打印）；无陈旧 batch；ODDS 3300 / results_data 3397（回填更新 3221、新增 0）。
- 步骤2：H2H≥3 0/14、近期 13/14、主客场 13/14、排名 0/14、新闻 0/14；步骤2.5 **仅美职(7M 459，实为 USL) 1 联赛**（亚冠乙/亚冠精英/日联赛杯/欧冠/英冠/解放者杯 6 联赛均无 7M 映射，正常，第七节 UNAVAILABLE）。
- 步骤3 链路标记齐全：Platt n=**2247**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。14 场全算完；快照/`_calc_result` 首选比分逐场 **14/14 一致**；headline 1:1 恰 4 场（= head_day_cap=4）。
- 步骤4.5 复盘 **10-13（12 场，赛果 12）**：方向 **8/12=67%**、单点 1/12=8%、双档 1/12=8%、至少一项 8/12=67%、λ偏差 **+0.17**（10-12 为 -1.11 → **反号**且回阈值内 → 不触发重拟合，昨日提示的连击已中断）。
- 步骤4.6 **采纳新参数**：`pk_degen_down 0.85→0.9`（pk base 58.39→tuned 59.03 = **+0.64pp ≥ 0.3pp 门槛 → 真采纳**）；bd 旋钮未变（bd_total_shift=0 / bd_min_total=2 / bd_gap=1 / bd_exclusive=1 / bd_lean_src='engine'）；仅 `_meta` 刷新（days 30→31、tuned_at 10-14、pk base/tuned 58.39/59.03、bd base 24.19→tuned 33.23、holdout 21.0→30.5）。optimizer 打 adopt=True。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **23** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%；均值变化率 5.72%）；global_goals PSI=0.0003 / home_away_ratio PSI=0.0335 均稳定 → 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-14 行（14 场 / 7 联赛）。

## 2026-10-13（14:00 常规流水线）— 全链跑通，12 场
**结果**：全链跑通，**12 场**（周二001–003 亚冠精英 x3 / 004–011 欧冠 x8 / 012 英冠 x1；赔率 12/12；**无冷启动、无别名行**）→ 非冷启动 12 场 → **1 档**：比分精选 6 场、大胆档 4 场；串关主表 4 条（方向 A/B + 信心 A/B，冷门 A/B 复用）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `ee9e45f`）。
- **纯快进，两处阻塞**：本地 HEAD `6b0cee5`（昨日报告）是云端 `96177f1` 的祖先（云端仅 3 个 10-12「data: 自动更新赔率+赛果」提交 10:49/12:57/21:15）→ `git merge --ff-only 96177f1`。阻塞①未跟踪 `results_history/2026-10-05.json` 被入站提交新增 → 备份 `_backup_20261013/pre_merge/` 后 `rm`；阻塞②`odds_data.json` 有本地改动 → `git checkout --` 丢弃（步骤0 会重建）后合并成功。
- 步骤0 `[DEDUP-ALIGN]` 生效（5 条明细 + 汇总，235/264 写盘，备份 `_hist_backup_2026-10-13`，仅在 `--results-only` 那轮打印）；无陈旧 batch；ODDS 3296 / results_data 3385（回填更新 3211、新增 0）。
- 步骤2：H2H≥3 0/12、近期 12/12、主客场 10/12、排名 0/12、新闻 0/12；步骤2.5 三联赛（亚冠精英/欧冠/英冠）**均无 7M 映射** → league_data 0 联赛（正常，第七节 UNAVAILABLE）。
- 步骤3 链路标记齐全：Platt n=**2242**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。12 场全算完；快照/`_calc_result` 首选比分逐场 **12/12 一致**。
- 步骤4.5 复盘 **10-12（10 场，赛果 10）**：方向 **4/10=40%**、单点 1/10=10%、双档 1/10=10%、至少一项 5/10=50%、λ偏差 **-1.11**（10-11 为 -0.26 → **连续两日同号且 |·|>0.2 → 已在回复提示触发离线重拟合 market_calib/Platt**）。
- 步骤4.6 **保持默认**：9 个旋钮与上一版**完全一致**（bd_min_total=2 / bd_gap=1 / bd_exclusive=1 / bd_total_shift=0 / bd_lean_src='engine' / pk_degen_down=0.85 / pk_lambda_caps=[2.6,3.0,3.2] / pk_lambda_w=[1.0,0.9,0.78,0.68] / pk_align_1x2=1）；仅 `_meta` 刷新（days 29→30、tuned_at 10-13、pk base 58.67→tuned 59.00、bd base 26.83→tuned 33.83、bd holdout 26.5→36.0）。optimizer 打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **22** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%；均值变化率 5.69%）；global_goals PSI 0.0004 / home_away_ratio PSI 0.0335 均稳定 → 已在回复提示离线重拟合。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-13 行（12 场 / 3 联赛）。

## 2026-10-12（14:00 常规流水线）— 全链跑通，10 场
**结果**：全链跑通，**10 场**（周一001 亚冠精英 x1 / 002+005 意甲 x2 / 003 瑞超 / 004 挪超 / 006 法乙 / 007 英超 / 008 西甲 / 009 巴甲 / 010 葡超；赔率 10/10；**冷启动 1 场 001**；无别名行）→ 非冷启动 9 场 → **1 档**：比分精选 6 场、大胆档 4 场；主表串关 3 行（方向串关 A / 信心串关 A / 冷门串关 A，生成器 len(parlays)=2）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `315e53e`）。
- **无分叉纯快进**：本地 HEAD `e160e7c`（昨日报告）是云端 `9322899` 的祖先（云端仅 3 个 10-11「data: 自动更新赔率+赛果」提交 10:00/11:20/17:41）→ `git merge --ff-only 9322899` 一次通过，无需 tag/reset，未被未跟踪文件阻塞。
- 步骤0 `[DEDUP-ALIGN]` 生效（6 行，235/263 写盘，备份 `_hist_backup_2026-10-12`，仅在 `--results-only` 那轮打印）；无陈旧 batch；ODDS 3280 / results_data 3375（回填更新 3201、新增 0）。
- 步骤2：H2H≥3 0/10、近期 9/10、主客场 9/10、排名 6/10（7M 13 队）、新闻 0/10；步骤2.5 取到 **8 联赛**（亚冠精英无 7M 映射）。
- 步骤3 链路标记齐全：Platt n=**2235**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。10 场全算完；快照/`_calc_result` 首选比分逐场 **10/10 一致**。
- 步骤4.5 复盘 **10-11（28 场，赛果 28）**：方向 **15/28=54%**、单点 3/28=11%、双档 8/28=29%、至少一项 18/28=64%、λ偏差 **-0.26**（10-10 为 +0.06 → 反号，非连续同向 → 不触发重拟合）。
- 步骤4.6 **保持默认**：10 旋钮与上一版**完全一致**（pk_lambda_caps[2.6,3.0,3.2] / pk_degen_down=0.85 / bd_total_shift=0 / bd_min_total=2 / bd_gap=1 / bd_exclusive=1 / bd_lean_src='engine'）；仅 `_meta` 刷新（days 28→29、tuned_at 10-12、pk base 58.97→tuned 59.31、bd base 27.76→tuned 35.00、holdout 29.44→40.00）。optimizer 打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **21** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）→ 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-12 行（10 场 / 9 联赛）。

## 2026-10-11（14:00 常规流水线）— 全链跑通，28 场
**结果**：全链跑通，**28 场**（周日001–028：韩职 x1 / 日乙 x1 / 日职 x1 / 荷甲 x2 / 意甲 x5 / 英冠 x1 / 西甲 x4 / 芬超 x1 / 挪超 x2 / 英超 x3 / 法甲 x2 / 德甲 x2 / 葡超 x1 / 巴甲 x1 / 美职 x1；赔率 28/28；无冷启动、无别名行）→ 非冷启动 28 场 → **3 档**：比分精选 18 场（6×3）、大胆档 12 场（4×3）→ 串关主表 8 条（方向 A/B/C、信心 A/B/C、冷门 A/B）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `b25301c`）。
- **并发作业处置**：本地 HEAD `7aeed5f`「report: 2026-10-11 足球预测报告」= 并行作业渲染器（title「2026年10月11日 竞彩足球28场比赛深度分析报告」，无串关/比分精选/大胆档标记），父=`59ca2b3`，**未跟踪 root `_` 脚本** → `git tag -f backup_20261011_pre 7aeed5f` + `git reset --hard 0667534`（云端含 3 个 10-10 数据提交：fdce1fc/4d98945/0667534）。
- 步骤0 `[DEDUP-ALIGN]` 生效（6 行，仅在 `--results-only` 那轮打印）；无陈旧 batch；ODDS 3273 / results_data 3347（回填更新 3173、新增 0）。
- 步骤2：H2H≥3 0/28、近期 28/28、主客场 26/28、排名 16/28（7M 36 队）、新闻 0/28；步骤2.5 取到 **13 联赛**；步骤3 链路标记齐全：Platt n=2231、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。28 场全算完；头条口径覆盖 28/28、变更 15 场；快照/`_calc_result` 首选比分逐场 **28/28 一致**（快照 `matches` 是 list，非 dict）。
- 步骤4.5 复盘 **10-10（30 场，赛果 29）**：方向 **19/29=66%**、单点 2/29=7%、双档 10/29=34%、至少一项 22/29=76%、λ偏差 **+0.06**（10-09 为 +0.71 → 反号且回阈值内 → 不触发重拟合）。
- 步骤4.6 **保持默认**：10 旋钮与上一版**完全一致**（pk_lambda_caps[2.6,3.0,3.2] / pk_degen_down=0.85 / bd_total_shift=0 / bd_min_total=2 / bd_gap=1 / bd_exclusive=1）；仅 `_meta` 刷新（days 27→28、tuned_at 10-11、pk base 58.93→tuned 59.29、bd base 25.71→tuned 33.75、holdout 26.11→32.22）。optimizer 打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **20** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）→ 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-11 行（28 场 / 15 联赛）。

## 2026-10-10（14:00 常规流水线）— 全链跑通，30 场
**结果**：全链跑通，**30 场**（周六001–030：日职 x2 / 韩职 x2 / 英超 x5 / 西甲 x4 / 意甲 x3 / 德甲 x6 / 法甲 x2 / 瑞超 x1 / 荷甲 x2 / 葡超 x1 / 沙职 x1 / 巴甲 x1；赔率 30/30；**无冷启动**、无别名行）→ 非冷启动 30 场 → **3 档**：比分精选 18 场（6×3）、大胆档 12 场（4×3）→ 串关 方向 A/B/C + 信心 A/B/C + 冷门 A/B/C（HTML 主表 9 条；生成器 `len(parlays)=6` 口径 = 方向+信心，冷门另渲）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `0871290`）。
- **无分叉，纯快进**：本地 HEAD `1fa38f9`（昨日报告）是云端 `5076fd3` 的祖先（云端仅 3 个 10-09「data: 自动更新赔率+赛果」提交）→ `git merge --ff-only 5076fd3` 即可。**唯一阻塞**：未跟踪 `odds_history/2026-10-01.json` 会被入站提交覆盖 → `cp` 到 `_backup_20261010/pre_merge/odds_history/` 后 `rm` 再合并（合并即由云端恢复）。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/262，写盘 262，备份 `_hist_backup_2026-10-10`）；无陈旧 batch；ODDS 3273 / results_data 3318（回填更新 3144、新增 0）。
- 步骤2：H2H≥3 0/30、近期 30/30、主客场 30/30、排名 14/30（7M 31 队）、新闻 0/30；步骤2.5 取到 **10 联赛**（沙职/韩职无 7M 映射）。
- 步骤3 链路标记齐全：Platt n=2231、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。30 场全算完；快照/calc 首选比分逐场 **30/30 一致**（注意快照场次键是 `id` 非 `matchNumStr`）；headline 1:1 恰 4 场（= head_day_cap）。
- 步骤4.5 复盘 **10-09（12 场）**：方向 **7/12=58%**、单点 1/12=8%、双档 2/12=17%、至少一项 8/12=67%、λ偏差 **+0.71**（10-08 为 -0.30 → **反号**，非连续同向 → 不触发重拟合）。
- 步骤4.6 **采纳新参数**：`pk_lambda_caps[2] 3.0→3.2`、`pk_degen_down 0.9→0.85`（pk base 57.78→58.15 = **+0.37pp ≥ 0.3pp 门槛**，真采纳）；bd 旋钮未变（bd_total_shift=0/bd_min_total=2/bd_gap=1），仅 `_meta` 刷新（days 26→27、bd base 26.67→32.96、holdout 20.0→26.11）。optimizer 打 adopt=True。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **19** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 日联赛杯 50.0%）→ 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout，仅被步骤0 数据更新改写）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-10 行（30 场 / 12 联赛）。

## 2026-10-09（14:00 常规流水线）— 全链跑通，12 场
**结果**：全链跑通，**12 场**（周五001 韩职 / 002 日职 / 003 德乙 / 004 瑞超 / 005 挪超 / 006 荷甲 / 007 荷乙 / 008 德甲 / 009 法甲 / 010 英冠 / 011 西甲 / 012 葡超；赔率 12/12；**无冷启动**、无别名行）→ 非冷启动 12 场 → **1 档**：比分精选 6 场（001/011/002/012/004/003）、大胆档 4 场（008/007/010/006）→ 串关 方向 A/B + 信心 A/B + 冷门 A/B（共 6 条组合）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动，云端 `981c92c`）。
- **并发提交处置**：本地 `00de329`「report: 2026-10-09 足球预测报告」= 并行作业渲染器（title「2026-10-09 竞彩足球深度分析报告」、review stub 仅 23 行），与云端分叉（云端领先 3 个 10-08 数据提交）→ `git tag -f backup_20261009_pre 00de329` + `reset --hard c12e4ef`（该提交**未跟踪 root `_` 脚本**，reset 无丢失）。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/262）；无陈旧 batch；ODDS 3254 / results_data 3306（回填更新 3132、新增 0）。
- 步骤2：H2H≥3 1/12、近期 12/12、主客场 12/12、排名 8/12（7M 17 队）、新闻 0/12；步骤2.5 取到 **10 联赛**（英冠/韩职无 7M 映射）。
- 步骤3 链路标记齐全：Platt n=2231、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。12 场全算完，快照/calc 首选比分 12/12 一致。
- 步骤4.5 复盘 **10-08（6 场）**：方向 **3/6=50%**、单点 0/6=0%、双档 0/6=0%、至少一项 3/6=50%、λ偏差 **-0.30**（10-07 为 -0.34 → **连续两日同号且 |·|>0.2**，已在回复提示触发离线重拟合）。
- 步骤4.6 **保持默认**：10 旋钮与上一版**完全一致**（pk_lambda_caps[2.6,3.0,3.0] / pk_degen_down=0.9 / bd_total_shift=0 / bd_min_total=2）；仅 `_meta` 刷新（days 25→26、tuned_at 10-09、pk 60.00→57.69、bd base 27.2→26.15、bd holdout 22.5→22.5）。optimizer 打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **18** 日 `league_baselines` 漂移 → 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0。predictions/index.html 插入 10-09 行（12 场 / 12 联赛各 x1）。

## 2026-10-08（14:00 常规流水线）— 全链跑通，6 场
**结果**：全链跑通，**6 场**（周四001-002 芬超 / 003-006 巴甲；赔率 6/6；无冷启动、无别名行）→ 非冷启动 6 场 → **1 档**：比分精选 6 场（002/004/006/003/005/001）、**大胆档 0 场**（两榜互斥 + 6 场已被精选占满，同 10-07）；串关 6 组（方向 A/B + 信心 A/B + 冷门 A/B）。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动）。
- **并发提交处置**：本地 `8563011`「report: 2026-10-08 足球预测报告」= 并行作业渲染器（title「竞彩足球深度分析报告」，无 JinBet 标记），日期=今日 → 不保留。`git tag -f backup_20261008_pre 8563011` + `reset --hard 9c442d4`（云端含 3 个 10-07 数据提交）。该提交只跟踪 `_calc_result.json` → 无 root `_` 脚本丢失。
- ❗**master 正本取法再踩坑**：本地 `master` ref = `897636a`，落后云端 `5e8ce50` 达 11 行（缺 RESULT_TEAM_NAME_MAP 5 条归一映射）→ 必须 `git fetch origin master` 后取 `FETCH_HEAD`。**`git show master:file` 默认不可信，先 fetch 再取。**
- 步骤0 `[DEDUP-ALIGN]` 生效（235/262，写盘 262，备份 `_hist_backup_2026-10-08`）；无陈旧 batch；ODDS 3193 / results_data 3300（回填更新 3126、新增 0）。
- 步骤2：H2H≥3 0/6、近期 6/6、主客场 5/6、排名 6/6（7M 12 队）；步骤2.5 取到 2 联赛（巴甲 160 / 芬超 105）。新闻 0/6。
- 步骤3 链路标记齐全：Platt n=**2231**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。6 场全算完，快照落盘。
- 步骤4.5 复盘 **10-07（6 场）**：方向 **2/6=33%**、单点 1/6=17%、双档 2/6=33%、至少一项 4/6=67%、λ偏差 **-0.34**（单日超阈；与 10-06 的 -0.14 同号但非连续 >0.2 → 暂不触发重拟合）。
- 步骤4.6 **保持默认**：10 旋钮与上一版**完全一致**（bd_total_shift=0 / bd_min_total=2 / pk_degen_down=0.9 / caps[2.6,3.0,3.0]）；仅 `_meta` 刷新（days 24→25、tuned_at 10-08、pk 60.00→60.40、bd 27.20→33.40、holdout 22.50→29.38）。optimizer 打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **17** 日 `league_baselines` 漂移 → 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-08 行（6 场 / 芬超 x2 + 巴甲 x4）。

## 2026-10-07（14:00 常规流水线）— 全链跑通，6 场
**结果**：全链跑通，**6 场**（周三001 芬超 / 002–006 巴甲 x5；赔率 6/6；无冷启动、无别名行）→ 非冷启动 6 场 → **1 档**：比分精选 6 场（002/003/006/005/004/001）、**大胆档 0 场**（两榜互斥 + 6 场已被精选占满）→ **串关 0 组**。gh-pages 单提交（ls-remote 核验）。master 未动（今日无脚本改动）。
- **无分叉**：本地 `bafcf39` 落后云端 3 个「data: 自动更新赔率+赛果」提交（10-06 10:17/11:54/18:20）→ `git merge --ff-only 5a5945a` 快进即可。**新踩坑**：合并被 10 个未跟踪历史文件（odds_history/results_history 09-24~09-29）阻塞 → 先 `cp` 到 `_backup_20261007/pre_merge/` 再 `rm` 后合并（这些文件被入站提交新增，合并即恢复）。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/262，写盘 262，备份 `_hist_backup_2026-10-07`）；无陈旧 batch；ODDS 3193 / results_data 3294（回填更新 3120、新增 0）。
- 步骤2：H2H≥3 场 0/6、近期 6/6、主客场 6/6、排名 0/6、新闻 0/6；步骤2.5 取到 **2 联赛**（巴甲 160 / 芬超 105）——但排名仍 0/6（step2 先于 step2.5，按既定顺序不重跑）。
- 步骤3 链路标记齐全：Platt n=**2231**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。6 场全算完，快照落盘。
- 步骤4.5 复盘 **10-06（12 场）**：方向 **7/12=58%**、单点 0/12=0%、双档 5/12=42%、至少一项 8/12=67%、λ偏差 **-0.14**（阈值内；前日 10-05 为 +0.80 → 反号，不触发重拟合）。
- 步骤4.6 **采纳新参数**：`bd_total_shift -1→0`、`bd_min_total 3→2`（全样本 base 28.33→tuned 34.79、**留出段 22.50→29.38 双段均 ≥0.3pp → 真采纳**，非 09-28 那种「无候选→回退默认」）；pk 旋钮未变（仅 `_meta` tuned_at 10-06→10-07、days 23→24、指标刷新）。内容变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **16** 日 `league_baselines` 漂移（均值变化率 5.72% / 标准差 11.34%；global_goals 0.0004、home_away_ratio 0.0334 均稳定）→ 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-07 行（6 场 / 芬超 x1 + 巴甲 x5）。

## 2026-10-06（14:00 常规流水线）— 全链跑通，12 场
**结果**：全链跑通，**12 场**（周二001–012：国际赛 x3 / 欧国联 x8 / 美职 x1；赔率 12/12；冷启动 2 场 002/010）→ 非冷启动 10 场 → **1 档**：比分精选 6 场（009/005/006/003/007/004）、大胆档 4 场（008/011/012/001）；串关 4 组（方向 A/B + 信心 A/B，冷门 A/B 复用）。gh-pages 单提交（ls-remote 核验）。master 未动（`f9fb275`，今日无脚本改动）。
- ❗**并发提交处置**：本地 HEAD `33b3a68`（两个非 JinBet 渲染器提交：`ad37d02`「report: 2026-10-05」把已发布 JinBet 10-05 页从 1801 行压到 432 行；`33b3a68`「report: 2026-10-06」生成 876 行同日期页；二者均只跟踪 `_calc_result.json`）→ `git tag -f backup_20261006_pre 33b3a68` + `git reset --hard 11e3132`（云端）。因两页日期分别=已有 JinBet 报告日(10-05)与本次产出日(10-06)，**不保留**，避免覆盖 JinBet 正版页。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/261，写盘 261，备份 `_hist_backup_2026-10-06`）；无陈旧 batch；ODDS 3181 / results_data 3282（回填更新 3108、新增 0）。
- 步骤2：H2H 0/12、近期 10/12、主客场 8/12、排名 0/12、新闻 0/12；步骤2.5 仅美职（7M 459，实为 USL）1 联赛（国际赛/欧国联无 7M 映射）。
- 步骤3 链路标记齐全：Platt n=**2231**、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、BRIER_OPT/KALMAN/CLV/DRIFT ON·生效、HEDGE ON·观察。
- 步骤4.5 复盘 **10-05（7 场）**：方向 **5/7=71%**、单点 0/7=0%、双档 1/7=14%、λ偏差 **+0.80**（n=7；前次可核算日 09-30 为 +1.02，符号同向但中间 10-01~10-04 无核算基数 → 暂不触发重拟合，继续观察）。
- 步骤4.6 **与上一版一致（无新采纳）**：10 旋钮完全未变（bd_total_shift=-1 / bd_min_total=3 / pk_degen_down=0.9 / pk_lambda_caps=[2.6,3.0,3.0]…）；仅 `_meta` tuned_at 10-05→10-06、days 22→23、指标刷新（pk base 59.13→59.57、bd base 27.17→33.91、bd holdout 17.86→27.86）。optimizer 仍打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **15** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / **日联赛杯 50.0%**（英联赛杯已退出名单））→ 已在回复提示离线重拟合 market_calib/Platt。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0、复盘页红线 grep 0。predictions/index.html 插入 10-06 行（12 场 / 国际赛 x3 + 欧国联 x8 + 美职 x1）。

## 2026-10-05（14:00 常规流水线）— 全链跑通，7 场
**结果**：全链跑通，**7 场**（周一001–007 全部欧国联；赔率 7/7，无冷启动/无别名行）。档数 **1 档** → 比分精选 6 场 / 大胆档 1 场（003 罗马尼亚vs瑞典）；串关 4 组。gh-pages 单提交（ls-remote 核验）。master 未动（`f9fb275`，今日无脚本改动）。
- **无并发分叉**：本地 HEAD == 云端 `cc500f2`（0/0）→ 直接追加单提交，无需 tag/reset。
- 步骤0：`[DEDUP-ALIGN]` 生效（235/260，写盘 260，备份 `_hist_backup_2026-10-05`）；无陈旧 batch；ODDS 3168 / results_data 3275（更新 3101、新增 0）。
- 步骤2：H2H 0/7、近期 7/7、主客场 6/7、排名 0/7；步骤2.5 欧国联无 7M 映射 → league_data 0 联赛（正常）。链路标记齐全，Platt n=2223。
- 步骤4.5 **无复盘**：`predictions/2026-10-04/pred_snapshot.json` 不存在 → 打印「无快照」跳过（10-02 起连续第 4 日无 JinBet 报告 → 无复盘三指标）。
- 步骤4.6 **保持默认**（10 旋钮全未变；仅 `_meta.tuned_at` 10-04→10-05，`days_used` 仍 22）。optimizer 仍打 adopt=True 勿误读。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；报告红线 grep 0。记忆随本次 chore 提交入库。
- DRIFT_MONITOR 连续第 **14** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。
- predictions/index.html 的 commited 版本本就含 IDE 注入的 `data-page-node-id`（10 处）——与根 index.html 不同，**该文件历史上已被注入且已入库，正常**，只需插入当日行。

## 2026-10-04（14:00 常规流水线）— 当日无在售赛事
**结果**：今日 **0 场** → 步骤1 后按规程终止（2/2.5/3/4 未执行），**无报告链接、无串关、无档位**。gh-pages 单提交（见下，ls-remote 核验）。master 未动。
- ❗**0 场已三源互证，勿再当提取故障排查**：① `_local_prepare.py` 从 SCHEDULE 提取 0 场（SCHEDULE 最新日期止于 2026-10-01）；② 体彩竞彩计算器 API 返回 `vtoolsConfig.offLineStopMessage = 抱歉，本彩种已停止销售`、matchInfoList 空；③ 500.com `trade.500.com/jczq/?date=2026-10-04` 显示「暂无赛事信息」。另：体彩赛果 API 在 09-29~10-05 区间仅返回 23 场（全 ≤09-30），10-01 起全 0；**网易竞彩 API 对近期所有日期返回空 → 网易主源已失效**。
- 步骤0：正本取 `git ls-remote origin master` = `f9fb275`（本地 master 引用不可信）；本轮**未见 `[DEDUP-ALIGN]` 行**（脚本已换成 f9fb275 版，行为正常，勿误判为缺文件）；无陈旧 batch；ODDS 3161 条、归档 87 日期。
- 步骤4.5 复盘 10-03：`predictions/2026-10-03/pred_snapshot.json` 缺失 → 打印「无快照…（该日可能未生成报告）」跳过；**无复盘三指标可报**。
- 步骤4.6 **保持默认**（10 旋钮全未变；仅 `_meta.tuned_at` 10-02→10-04，`days_used` 仍 22 —— 10-01~10-03 无新赛果可核算）。optimizer 仍打 adopt=True 勿误读。内容有变化 → 随本次 chore 提交 selection_tuning.json。
- ❗传 4 状态（**与 10-02 不同，本次不丢弃**）：本地 gh-pages 有两个**非 JinBet 流水线**的未推送提交 —— `21a7771`「report: 2026-10-03」实为 **北单 27 场深度分析报告**（标题含「北单」，非竞彩）；`9de6547`「report: 2026-10-04」实为「AI 足球预测报告 · 2026-10-04」16 场、**无串关推荐/比分精选/大胆档小节** → 非 JinBet 渲染器。处置 = `git tag backup_20261004_pre 9de6547` + `git reset --soft 21a7771`（保留两页与索引行，避免毁掉并行作业成果）→ 与数据刷新合为一条 chore 提交推 gh-pages。两页红线 grep 均 0。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；记忆随本次 chore 提交入库（防次日 reset 回退）。

## 2026-10-02（14:00 常规流水线）— 当日无在售赛事
**结果**：今日 **0 场**（`_local_prepare.py` 对 2026-10-02 从 SCHEDULE 提取 0 场；Trae Work 并行页面标题「2026年10月2日 足球新闻汇总报告（当日无竞彩在售场次）」双证）→ 按规程终止预测报告链（步骤 2/2.5/3/4 均未执行），未生成 `predictions/2026-10-02/index.html` → **无报告链接、无串关、无档位**。master `ce309b9 → f9fb275`（gen_review 修复，ls-remote 核验）；gh-pages 单提交见下。
- 并发作业：本地 HEAD `4d62aac`（今日早版报告，父=云端 `1739e04`，仅跟踪 index.html/odds_data/predictions，**未跟踪 root `_` 脚本**）→ `tag backup_20261002_pre` + `reset --hard 1739e04` + 重跑。**该早版本身就是「当日无竞彩在售场次」空页 → 0 场是真无赛事，不是提取失败。**
- 步骤0 `[DEDUP-ALIGN]` 生效（235/257，写盘 257，备份 `_hist_backup_2026-10-02`）；无陈旧 batch；ODDS 3161 / results_data 3275（回填更新 3101 条、新增 0）。`dedup_results_history.py` 在根目录。
- 步骤4.5 复盘 10-01：预测 1 场（周四001 美职 纽约红牛 vs 圣路易城），**赛果到 0 场** —— `results_data.json` 最新日期仅到 `2026-09-30`，该场官方结果尚未归档 → 复盘三指标 **0/0**（无核算基数）、λ偏差 +0.00。页面仍输出累计基准（23 比赛日 / 311 场：方向 58.8%、单点 12.2%、双档 18.6%）。**赛果缺档 ≠ 引擎失手，勿据此判定方向连击。**
- 步骤4.6 **保持默认**（10 旋钮全未变；仅 `_meta.tuned_at` 10-01→10-02，`days_used` 仍 22 —— 因 10-01 无赛果，可核算天数未增长）。optimizer 仍打 adopt=True 勿误读。
- **修复 gen_review.py 两处 0 赛果边界 bug（新增，已同步 master）**：① `misses` 为空即断言「方向全部命中」→ 0 赛果日误报，改为 `nres==0` 时输出「赛果尚未归档（0 场可核算）；官方结果更新后本页自动补算。」；② 逐场行对无赛果场次渲染 ✘（误示失手）→ 改为灰色 ⏳。落盘 master `tools/prediction/gen_review.py`（该文件 master 为 **LF**、工作盘为 CRLF → 须先做 CRLF→LF 行尾归一，否则整文件行尾 churn）。
- 根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；复盘页红线 grep 命中 0。
- 记忆随本次 chore 提交入库（防次日 reset 回退）。

## 2026-10-01（14:00 常规流水线）
**结果**：全链跑通，**1 场**（赔率 1/1，无冷启动/无别名行）。gh-pages `9eda23a → 待核验`；master 未动（今日无脚本改动，`4b887f9`）。红线 grep 报告与复盘页均 0；根 index.html 无 `data-page-node-id`（未 checkout）。
- 并发作业：本地 HEAD `2611c77`（今日早版报告，父=云端 9eda23a，**未跟踪 root `_` 脚本**，只改 index.html/数据/predictions）→ `tag backup_20261001_pre` + `reset --hard 9eda23a` + 重跑全链单提交。注意该早版把 root index.html 删了 9.6 万行（`-96928`），reset 回云端后由步骤0 重建，正常。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/256，写盘 256 文件，备份 `_hist_backup_2026-10-01`）；无陈旧 batch；ODDS 3161 / results_data 3275（更新 3103 条、新增 0）；`dedup_results_history.py` 在根目录。
- 1 场：周四001 美职 纽约红牛 vs 圣路易城。步骤2.5 美职(7M 459，实为 USL) 1 联赛；H2H 0/1、近期 1/1、主客场 0/1、排名 0/1。
- 头条 `1:2` 9.3%（与 `top_scores[0]` 1:1 13.2% 跨象限，设计允许）；快照/`_calc_result`/报告三处首选一致（报告渲染 `1-2`）。方向 客胜 56.5%、星级 3、让球 +1·让球负 EV 1.028、冷门 中 42.2%、λ总 3.05。
- 1 场 → **0 档**（比分精选/大胆档均 0 场）、**串关 0 组**。前日回顾：09-30 两场比分精选均 ❌ 未中（实际 2-1 / 1-1）。
- 复盘 09-30（2 场）：方向 **1/2=50%**、单点 0/2=0%、双档 0/2=0%、λ偏差 **+1.02**（n=2；昨日 -0.10 → 反号，不触发重拟合）。
- 4.6 **保持默认**（10 旋钮全未变，仅 `_meta.tuned_at` 09-30→10-01 / days 保持 22；optimizer 打 adopt=True 勿误读）→ 内容有变化仍重跑报告；无真实参数变更。
- DRIFT_MONITOR 连续第 **13** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。
- 记忆已随 report 提交入库（防次日 reset 回退）。

## 2026-09-30（14:00 常规流水线）
**结果**：全链跑通，2 场（赔率 2/2，无冷启动/无别名行）。gh-pages `92321cb → 4dad411`（ls-remote 核验，快进）；master 未动（今日无脚本改动，`9886e71`）。线上报告/复盘/索引/selection_tuning 破缓存全 200（新页首次 404 → 等 45s 转 200）；红线 grep 报告与复盘页均 0。
- 并发作业：本地 HEAD `657a70c`（今日早版报告，父=云端 92321cb，**无未提交改动**，只跟踪 `_calc_result.json`）→ `tag backup_20260930_pre` + `reset --hard 92321cb` + 重跑全链单提交。**注意**：该早版提交把 `odds_data.json` 删了 8 万行（云端→早版 diff 显示 -80338），reset 回云端后由步骤0 重建，正常。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/255，255 文件写盘）；无陈旧 batch；ODDS 3162 / results_data 3273（回填更新 3102 条、新增 0）；`dedup_results_history.py` 在根目录。
- 2 场：周三001/002 亚运男足（韩国亚vs中国亚、乌兹别亚vs日本亚）。步骤2.5 亚运男足无 7M 映射 → league_data 0 联赛（正常）；H2H≥3 场 0/2、近期状态 2/2、排名 0/2。
- 头条口径 2/2、变更 1 场（002 乌兹别亚vs日本亚 → 0:2，跨象限；001 保持 2:0）；`top_scores` 纯概率降序 2/2。卡片「比分双档」概率（18.0/12.4）高于快照 top_scores（14.3/11.1）属 prob_temp=1.20 重归一后的显示口径，非不一致。
- 串关 2 组（方向 A 2串1 @1.69 / 53.5%；信心 A 比分腿 001 2-0 × 002 0-2 @32.50）。前日回顾：方向串关 A/B **均 ✅ 全中**。
- 复盘 09-29（15 场）：方向 **13/15=87%**、单点 5/15=33%、双档 4/15=27%、至少一项 93%、λ偏差 **-0.10**（n=15，阈值内；昨日 -0.98 → 反号不连续）。方向 ≥50% 连续第 2 日、λ偏差连续 2 日在阈内 → 不触发重拟合。
- 4.6 **采纳新参数**：`bd_total_shift 0→-1`、`pk_degen_down 1.0→0.9`（pk base 59.55→60.00 adopt；bd base 28.41→35.45、**holdout 25.71→37.86 同步改善** → 真采纳，非回退默认）；days 21→22。内容变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 **12** 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。global_goals/home_away_ratio 仍稳定。
- 记忆已随 chore 提交入库（防次日 reset 回退）。

## 2026-09-29（14:00 常规流水线）
**结果**：全链跑通，15 场（赔率 15/15，无冷启动/无别名行）。gh-pages `e94de92 → 449aa18`（ls-remote 核验，快进）；master 未动（今日无脚本改动）。线上报告/复盘/索引/selection_tuning 破缓存全 200；红线 grep 0（报告与复盘页均 0）。
- 并发作业：本地 HEAD 为 12:49 的早版报告 `244dbfa`（父=云端 e94de92，只跟踪 `_calc_result.json`，**未跟踪 root `_` 脚本**）→ `tag backup_20260929_pre` + `reset --hard e94de92` + 重跑全链单提交。**本地 master 分支停在 897636a（behind 55）→ 取正本须用 `git ls-remote origin master` 的 SHA（本次 6a5d078），不可用本地 `master:` 引用。**
- 步骤0 `[DEDUP-ALIGN]` 生效（235/254，6 行）；无陈旧 batch；ODDS 3160 / results_data 3258；`dedup_results_history.py` 在根目录（tools/prediction/ 无）。
- 15 场：周二001–015 亚运女足 x2 / 国际赛 x2 / 日联赛杯 x4 / 欧国联 x7。步骤2.5 四联赛全无 7M 映射 → league_data 0 联赛（正常）；排名注入 0/15，H2H≥3 场 0/15。
- 头条口径 15/15、`top_scores` 纯降序 15/15；分布 2:0 x4 / 1:0 x3 / 0:2 x3 / 1:2 x3 / 1:1 x2 / 2:1 x1（1:1 未超 cap）。串关 4 组（方向 A/B + 信心 A/B，冷门 A/B 复用）。前日回顾读 09-28 页：3 组串关全中 1 组。
- 复盘 09-28（8 场）：方向 3/8=38%、单点 0/8=0%、双档 2/8=25%、λ偏差 **-0.98**（n=8；符号 -0.39/+0.70/-0.98 不连续 → 不触发重拟合）。
- 4.6 **采纳新参数**：`bd_total_shift -1→0`、`bd_min_total 2→3`（optimizer 报 bd base 26.43→36.43、**holdout 25.71→35.71 也改善** → 本次是真采纳，非回退默认）；pk 旋钮未变。内容变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 11 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。
- 记忆已随 chore 提交入库（防次日 reset 回退）。

## 2026-09-28（14:00 常规流水线）
**结果**：全链跑通，8 场（赔率 8/8，无冷启动）。gh-pages `4e4993b → 待核验`；master 未动（今日无脚本改动）。红线 grep 0。
- 并发作业：本地 HEAD 为今早早版报告 `c77c1bd`（父=云端 4e4993b，只跟踪 `_calc_result.json` 一个 `_` 文件，无 root 脚本风险）→ `tag backup_20260928_pre` + `reset --hard 4e4993b` + 重跑全链单提交。
- 步骤0 `[DEDUP-ALIGN]` 生效（6 行）；无陈旧 batch；ODDS 3145 / results_data 3250。
- 8 场：国际赛 x2 / 欧国联 x6。步骤2.5 两联赛均无 7M 映射 → league_data 0 联赛（正常）；排名注入 0/8。
- 头条口径 8/8；1:1 恰 4 场（= head_day_cap）。calc/snapshot/报告首选比分 8/8 一致（报告用短横线 `2-0` 格式，核对时注意别拿 `2:0` 比）。
- 复盘 09-27（9 场）：方向 6/9=67%、单点 11%、双档 22%、λ偏差 **+0.70**（n=9；与前日 -0.39 反号 → 不触发重拟合）。
- ❗4.6 **本次有大变化**：`bd_total_shift 0→-1`、`bd_min_total 3→2`（大胆档回退默认）；比分精选旋钮未变。原因：留出段（末 6 日）四个候选格目标值全为 30.00（逐日命中互换后聚合相等）→ `full-base≥0.3 且 hold-hold_base≥0.3` 恒不成立 → 脚本按设计「无候选满足就保留默认」写默认值。**注意**：脚本 `out = dict(DEFAULT_TUNING)` 起步，不继承上一版已采纳值，因此「未再确认」= 回退默认，这是设计行为（全样本上 shift=0/mt=3 为 34.75 vs 默认 27.75，属样本内差异）。内容变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 10 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。

## 2026-09-27（14:00 常规流水线）
**结果**：全链跑通，9 场（赔率 9/9，无别名行/无冷启动）。gh-pages `ee03b34 → 3f96885`（ls-remote 核验，快进）；master 未动（今日无脚本改动）。线上报告/复盘/索引/selection_tuning 全 200（新文件首次 404 属 Pages 部署延迟，等 60s 转 200）；红线 grep 0。
- 并发作业处置：本地未推送 `dd58cc7`（09-27 早版报告，基于 f954215，**未跟踪 root `_` 脚本**——只跟踪 `_calc_result.json` 数据文件）与云端 ee03b34（3 个 09-26 数据提交）分叉 → `git tag -f backup_20260927_pre dd58cc7` + `reset --hard ee03b34` + 重跑全链单提交。reset 前可 `git ls-tree <db> --name-only | grep '^_'` 预判是否需事后恢复脚本。
- ❗❗ **本次 reset 的真损失在记忆文件**：`.workbuddy/memory/` 被 gh-pages 跟踪，而 MEMORY.md 的 09-26 增补与 automation memory 的 09-26 条目都是「已跟踪未提交」的工作区改动 → `reset --hard` 直接回退。事后按会话初始读到的原文逐条恢复。**教训：记忆写完必须 `git add .workbuddy/memory` 并随当日或次日 chore 提交入库。**
- 步骤0 `[DEDUP-ALIGN]` 生效（235/252）；无陈旧 batch；ODDS 3136 / results_data 3241。
- 9 场：韩职 x1 / 国际赛 x1 / 荷乙 x1 / 欧国联 x5 / 美职 x1。步骤2.5 取到 2 联赛（美职/荷乙）；排名注入 0/9（无 7M 队名映射）。
- 头条口径覆盖 9/9：1:1 / 1:1 / 2:1 / 2:1 / 1:2 / 2:1 / 2:1 / 1:1 / 1:2（1:1 恰 3 场，未超 head_day_cap=4）。
- 报告 9 场卡片 / 串关 4 组（方向 A/B + 信心 A/B，冷门 A/B 复用信心腿）。前日回顾读 09-26 已发布页：8 组串关全中 2 组（方向B/方向C 全中）。
- 复盘 09-26（24 场）：方向 18/24=75%、单点 3/24=12%、双档 3/24=12%、至少一项 75%、λ偏差 **-0.39** 球/场（单日超阈但与前后几日符号不一致 → 不触发重拟合）。
- 4.6：**保持默认**（10 旋钮完全未变，仅 `_meta` 刷新 days 18→19 / tuned_at / 指标；optimizer 打 adopt=True 勿误读）。内容变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 9 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。
- ⚠️ 步骤3 链路标记真实文案 = `MARKET_BLEND_PROB ON  市场概率混合已启用(V3.2)` + `SCORE_ALIGN ON  比分矩阵对齐发布的 1X2 已启用(V3.3)`，**旧串「市场混合(」「比分矩阵对齐发布1X2」已 grep 不到** → 按 `MARKET_BLEND_PROB|SCORE_ALIGN|ON·生效` 核。

## 2026-09-26（14:00 常规流水线）
**结果**：全链跑通，25 场（赔率 25/25，无别名行）。gh-pages `1588e1c → f954215`（ls-remote 核验，快进）；master `ee1a7a4 → ecdc6d2`。线上报告/复盘/索引/selection_tuning 全 200，红线 grep 0。
- 并发作业处置：本地未推送 `05f3996`（09-26 早版报告，无快照/复盘，且**把 root `_` 脚本与 league_data.json 纳入跟踪**）→ `git tag -f backup_20260926_pre 05f3996` + `reset --hard 1588e1c`。
- **❗新踩坑**：`reset --hard` 会把并发提交已跟踪的 `_gen_report.py / _fetch_league_data.py / _league_match.py / league_data.json` **从磁盘删除** → 必须 `git show backup_<tag>:<路径> > <路径>` 逐个恢复（本次 4 个）。以后先打 tag 再 reset。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/251）；无陈旧 batch；ODDS 3131 / results_data 3217。
- 25 场：亚运男足 x2、日乙 x5、欧国联 x7、荷乙 x2、国际赛 x2、美职 x7。步骤2.5 取到 3 联赛（日乙/美职/荷乙）；**美职 7M id 459 实为 USL，报告按 UNAVAILABLE 只出说明、不落表**（正常，勿当 bug）。
- **新增 ALIAS（`_league_match.py`）**：新潟天鹅→新潟天鵝、甲府风林→甲府風林、赫拉克勒→荷华高斯、罗达JC→洛达、瓦尔韦克→RKC华域克 → 排名注入 3/25→7/25（14 队）；已同步 master `tools/prediction/league_match.py`（master 原副本缺 荷乙/ALIAS 补充）。
- 引擎 25 场全算完；头条口径覆盖 25/25、变更 20 场；快照/报告首选比分逐场比对 **25/25 一致**。档数 2 档 → 比分精选 12 场（6+6）；串关 5 组。
- 复盘 09-25（13 场）：方向 7/13=54%、单点 15%、双档 15%、λ偏差 +0.16 → 阈值内。
- 4.6：**保持默认**（10 旋钮全未变，仅 `_meta` 刷新 days 17→18 / tuned_at；optimizer 打 adopt=True 勿误读）；内容变化 → 重跑报告 + 提交 selection_tuning.json。
- DRIFT_MONITOR 连续第 8 日 `league_baselines` 漂移 → 回复提示离线重拟合 market_calib/Platt。
- 未同步 master 的其他脚本：`tools/prediction/gen_report.py` 已落后本地（无 CUP_EXTRA 杯赛卡）→ **勿用 master 副本覆盖本地 `_gen_report.py`**。

## 2026-09-24（14:00 常规流水线）
**结果**：全链跑通，8 场（赔率 8/8，无别名行）。gh-pages `978d04a → a8bd000`（ls-remote 核验，无 rebase）；线上报告/复盘/索引均 200（**本次 Pages 延迟更久：连续 404 约 2 分钟才转 200**，勿因两次 404 就判失败，用 `git ls-tree` 先确认云端文件在）；红线 grep 0。无脚本改动 → 未同步 master。
- ❗本地已有并发作业的未推送提交 `d75721a`（09-24 早版报告+odds，基于 635d074），与云端（978d04a = 3 个 09-23 数据提交）**分叉** → 处置 = `git tag backup_20260924_pre d75721a` 备份后 `git reset --hard 978d04a` + 重跑全链单提交，直接快进推送（比 09-19 的 `checkout -- .` 更省事，因当日数据全部要重算）。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/249，6 行）；无陈旧 batch；步骤0b 回填 ODDS 3032 条 / results_data 3196 条（备份 `_hist_backup_2026-09-24`）。
- 8 场：001-003 国际赛（日本vs乌拉圭、韩国vs厄瓜多尔、中国vs马尔代夫）、004-008 欧国联（科索沃vs爱尔兰、葡萄牙vs威尔士、荷兰vs德国、塞尔维亚vs希腊、挪威vs丹麦）。003 冷启动（缺近期战绩）；步骤2.5 两联赛均无 7M 映射 → league_data 0 联赛（正常）；排名注入 0/8。
- 头条口径 8/8：1:0 / 1:1 / 4:0 / 1:1 / 2:0 / 1:1 / 1:1 / 2:1（1:1 恰 4 场 = `head_day_cap` 上限）；快照/报告一致，`top_scores` 仍纯概率降序。
- 档数：8 场、非冷启动 7 → **1 档**；比分精选 6 场（005/002/001/007/004/008，003 冷启动未纳入）、大胆档 1 场（006 荷兰vs德国：稳档1-1 / 量级1-3 / 极限2-3）、串关 6 组（方向A/B、信心A/B、冷门A/B）。
- 复盘 09-23（3 场）：方向 2/3=67%、单点 0/3=0%、双档 2/3=67%、λ偏差 **+0.82**（n=3）。方向 ≥50% 连续第 3 日；λ偏差由负转正（09-21 -3.25、09-22 -1.34、09-24 +0.82）→ 非同向连续，继续观察。
- 4.6：**保持默认**（10 旋钮完全未变，仅 `_meta.tuned_at` 09-23→09-24；optimizer 仍打 adopt=True，勿误读）。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- 提交 `git add -u` + 显式 add（249 文件）；根 index.html 无 `data-page-node-id`（grep=0，未 checkout）。predictions/index.html 补 09-24 行（8 场 / 国际赛 x3 + 欧国联 x5）。
- 趋势：DRIFT_MONITOR 连续第 6 日 `league_baselines` 漂移（亚冠精英 51.97% / 德乙 50.0% / 英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。

## 2026-09-23（14:00 常规流水线）
**结果**：全链跑通，3 场（赔率 3/3，无别名行）。gh-pages `5e27fdb → 待核验`；红线 grep 0。
- ❗**本地已有并发作业（Trae Bot 12:46）的未推送提交 3fb1f01**（09-23 早版报告+odds），落在云端 HEAD 之上无分叉 → 处置=`git reset --soft 5e27fdb` 后重跑全链再单提交，避免两条同名 report 提交。推送仍须先 `ls-remote` 取真实 SHA。
- 步骤0 `[DEDUP-ALIGN]` 生效（6 行）；无陈旧 batch。**注意**：`chain` 字段在 `_calc_result.json` 里并不存在（顶层只有 calibration/matches/today）→ 链路标记只在 `_calc_engine.py` 的 stdout 日志里核对（`grep '市场混合\|SCORE_ALIGN\|ON·生效' _s3.log`），**别去 HTML/snapshot 里找**（公开页按红线本就不该有方法论）。
- 3 场：001/002 亚运男足（中国亚vs阿联酋亚、日本亚vs泰国亚）、003 美职（西雅图vs盐湖城）。步骤2.5 亚运男足无 7M 映射 → league_data 仅美职 1 联赛（正常）。
- 头条口径 3/3 覆盖、2 场变更（001→1:1 15.3%、003→2:1 11.9%；002 保持 2:0）。快照/`_calc_result` 一致，`top_scores` 仍纯概率降序。**比分精选仅 1 场**（003，001/002 缺近期战绩未纳入）；**大胆档 0 场**；**串关 0 组**（3 场、高信心仅 1 场 + 高风险 2 场，从严后不成立）。
- 复盘 09-22（4 场）：方向 3/4=75%、单点 1/4=25%、双档 0/4=0%、λ偏差 **-1.34**（n=4）。方向 <50% 连击已中断（09-21 100%/n=1、09-22 75%）；λ偏差连续两日偏低但样本极小（09-21 n=1 -3.25、09-22 n=4 -1.34），EWMA 比值 0.996 正常。
- 4.6：**保持默认**（10 旋钮完全未变，仅 `_meta` 刷新 base 59.38→60.00 / tuned 60.62→61.25 / tuned_at；optimizer 仍打 adopt=True，勿误读）。内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- 提交用 `git add -u` + 显式 add；根 index.html 无 `data-page-node-id`（grep=0，未 checkout）；`predictions/index.html` 的 09-23 行（3 场 / 亚运男足 x2 + 美职 x1）由并发提交带入且核对无误。
- 趋势：DRIFT_MONITOR 连续第 5 日 `league_baselines` 漂移（亚冠精英 51.97%/德乙 50.0%/英联赛杯 18.03%）→ 已在回复提示离线重拟合 market_calib/Platt。

## 2026-09-22（14:00 常规流水线）
**结果**：全链跑通，4 场（赔率 4/4，无别名行）。gh-pages `c02ad64 → 6ac6872`（ls-remote 核验），线上报告/复盘/索引/selection_tuning 全 200（首次 404 = Pages 部署延迟，**等 50 秒重试即 200**），红线 grep 计数 0。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/247）；无陈旧 batch；复跑 results-only 落文件后 grep 才看到 DEDUP 行（tail 会截掉）。
- 4 场：001 韩国亚vs沙特阿拉伯（亚运男足）、002/003/004 英锦标赛。步骤2.5 两联赛均无 7M 映射 → league_data 0 联赛（正常）。
- 头条口径 4/4 覆盖、2 场变更（002/004→2:1）；快照 `headline` 与报告三处一致，`top_scores` 仍纯概率降序（属设计）。串关 2 组。
- 复盘 09-21：仅 1 场（中国女 5:1 菲律宾女），方向 1/1=100%、单点/双档 0/1、λ偏差 -3.25（单场极端，n=1）。偏差符号 = 预测 − 实际。
- 4.6：**保持默认**（10 旋钮未变，仅 `_meta` 刷新 tuned_at/ pk 指标；optimizer 仍打 adopt=True，勿误读为「采纳新参数」）；内容有变化 → 重跑报告 + 提交 selection_tuning.json。
- **❗本次无 rebase**：本地 HEAD 已在云端之上（前一提交 8520597 = 昨晚生成的旧版 09-22 报告，3 场未推）→ 追加提交后直接快进推送。推送前 `ls-remote` 仍为 c02ad64 未变。
- 提交 `git add -u`（252 文件）+ 本次提交已含 predictions/2026-09-22 三件套与 predictions/index.html（索引 09-22 行手工从 3 场改为 4 场 / 亚运男足 x1 + 英锦标赛 x3）；根 index.html 无 `data-page-node-id`（未 checkout）。
- 趋势：方向命中率连续两日 <50%（09-19 43%、09-20 46%）；DRIFT 连续第 4 日 `league_baselines` 漂移 → 已在回复提示离线重拟合 market_calib/Platt。

## 2026-09-20（14:00 常规流水线）
**结果**：全链跑通，30 场（赔率 30/30，无别名行/重复对）。gh-pages `e7d4e95 → 1fe3188`（ls-remote 核验），线上报告/复盘/selection_tuning 均 200，红线 grep 为空。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/245）；无陈旧 batch；复跑 results-only 落日志验证 DEDUP 行（tail 会截掉该行，**必须落文件再 grep**）。
- 复盘 09-19：方向 13/30=43%、单点 7%、双档 20%、λ偏差 +0.33（单日超阈；09-18 为 -0.09，非持续，未触发重拟合，继续观察）。
- DRIFT 第 3 日 league_baselines 漂移（德乙 50%/韩职 16.67%）→ 已回复提示离线重拟合 market_calib/Platt。
- 4.6：**参数旋钮全部未变**，仅 `_meta` 随 15 天窗口刷新（pk 60.67 vs base 59.33、bd 38.0 vs 29.67 均为既有参数再确认）；重跑报告+提交 selection_tuning.json。
- rebase 冲突照例 3 文件（index.html/odds_data.json/results_data.json），`--theirs` 一次通过。
- league_data.json 历来不入库（untracked，保持）。

## 2026-09-18（晚6：009–013 五连 1:1 质疑 → 引擎 B 概率校准，非流水线）
**触发**：用户「009-013，五场1：1，从概率学上说，可能性低到不可能发生」。
**核查（重要，下次同类质疑照此回答）**
- **不是 bug**：联合分布众数 = (λh 格, λa 格)，两队 λ 同落 [1,2) 就必然给 1:1；1248 场样本押 1:1 占 **39.0%**，与基础频率 12.79% 无矛盾。
- **不是噪音**：押 1:1 命中 **16.63%** ＞ 盲猜 12.79%。
- **要点**：必须区分「预测同分」与「结果同分」——五场实际全 1:1 概率 ≈1.4e-5（用户直觉对），但报告从未如此声称，单点只有 10~13%。五场与可能比分2 的差距 0.6~3.3pp（四场 1pp 内）→ 是贴脸并列，不是自信判断。
- **market_mix=0.70 被反证有效**：融合 vs 纯模型模态分歧 41.3%（515/1248），分歧场融合 14.56% ＞ 纯模型 12.62% → 勿下调。
**真缺陷 + 修法**：引擎 B 申明概率全线低报（申明/实际：头条 11.76/16.43、Top3 31.68/37.98、±1球 62.91/68.91）。新增 `DEFAULT prob_temp=1.20`，`predict()` 在 `blend_market` 后按 `p^T` 重归一。单调 → 1248/1248 场选取不变、1X2 未受影响；修后 ±1球 68.75%（实际 68.91%）。γ 定标法：前半段拟合、后半段样本外（Brier −0.29%/LogLoss −0.49%）。
**落盘**：gh-pages `1779d87`、master `bde0ab7`。**下次要点**：① 诊断"申明是否失准"看「申明 vs 实际」对照表，别看 Brier 单指标；② master 版 `score_engine.py` 是 **CRLF**，写入时须转回 CRLF 否则整文件行尾 churn；③ Edit 又出现一次「回报成功但源码未变」（DEFAULT 块），靠 `grep -n prob_temp`（应命中 2 处）抓到 → 改完必 grep 复核。

## 2026-09-18（晚4：报告措辞/列名改造，非流水线）
**触发**：用户「让球判读改成让球可信度（下面用可用慎用）；最可能比分改成可能比分1/可能比分2（预测两个）；可信度描述也用可用慎用；最可能进球改成可能进球」。
**做法**：只改渲染脚本 `_gen_report.py` → 重跑 `_gen_report.py` → 推 gh-pages；再同步 master `tools/prediction/gen_report.py`（须去下划线：`_optimize_selection.py`/`_calc_engine.py`/`import _league_match`）。
**要点（下次改报告措辞直接照做）**
- 词表全站统一 **可用 / 慎用 / 别跟**（+ 数据不足）。让球分档唯一实现 = 新增 `rq_grade(ev, conf)`（4.1 表与逐场卡片共用）：EV≥1.10 且置信≥中 可用 / EV≥1.00 慎用 / 其余别跟。
- 4.2 列：可能进球(主)/(客)、可能比分1、可能比分2（各附概率，原独立「概率」列并入格内，列数仍 11）；4.1 列 7 改「让球可信度」。
- 踩坑：`txt, cls = rq_grade(...)` 顺序别写反（写成 `cls, txt` 会在页面出现字面量 `tag-red`）；两次 Edit 回报成功但源码未变 → **改完必须 grep 源码 + 生成后 grep 旧词**（验收：`让球判读`/`最可能比分`/`不可信`/`有偏离` 计数须为 0）。
**落盘**：gh-pages `a333f50`、master `024e10d`；线上已复核。

## 2026-09-18（晚3：工作盘脚本/资产全量纳管到 master，非流水线）
**触发**：用户「`_local_prepare.py` 需要纳管，另外其他的文件也要放到云上」。
**做法（可复用）**：逐文件比对不能只按文件名 —— master 副本做过**仓库根自适应**（`BASE=dirname(__file__)` → `_repo_root()` 向上找 `results_history/`）。先「去自适应」再 diff，才能区分「真旧」与「仅路径改造」。本次 46 个完全一致、6 个仅路径差异（master 更健壮，不动）、仅 2 个真需同步。
**动作**：master `tools/prediction/` 补 47 个脚本（去 `_` 前缀）→ 该目录现 101 个 .py；`gen_report.py` 覆盖为今日三引擎版；`local_prepare.py` 用逆变换重建（保留 `_repo_root()` + 今日去重/容错）；补 `bt_rows2.json`/`dir_rows.json`/`official_results_cache.json`/`league_data.json`；刷 master 根 `platt_params.json`(→09-18/n=2020) 与 `league_profile.json`；`tools/archive/workbench_20260918.tar.gz` 收工作盘其余产物（4.49MB/215 文件）。101 个脚本 py_compile 全通过。
**落盘**：master `2b7ecc5` → `c2ccdec`（ls-remote 核验）。
**下次要点**：① 新增脚本一律「工作盘 `_foo.py` ↔ master `tools/prediction/foo.py`」两处同步，**带 `_` 前缀会被 master `.gitignore` 任意层级忽略**；② 同步时须把文件内 `_xxx.py` 引用与 `import _xxx` 一起去下划线；③ master 副本的 `_repo_root()` 改造**别用本地文件直接覆盖**；④ 重拟合 `platt_params.json`/`league_profile.json` 后要刷 master 根的快照。

## 2026-09-18（晚2：修复上游别名行——4 场丢让球盘/比分盘）
**触发**：用户反馈「003/004/012 明明有让球盘却说没有；引擎B的比分还是原来的」。
**根因**：`scripts/matches_data.json` 18 行而真实 14 场 —— SCHEDULE 同场生成「官方简称行（带赔率/让球/比分盘/matchId 5498xxx）」+「长名行（2041xxx，赔率与战绩全空）」两行，`_calc_engine.py` 用 dict 覆盖后写胜 → 保留空行 → 该场同时丢让球盘（4.1 显示「无让球盘」）+ 比分盘 + 球队评级历史（引擎 B 退化成 1:1）。核对 results_history：沃夫斯堡 20 场 / 布城 6 / 奥斯KFUM 11 → **官方简称才是 canonical，长名是污染**。
**处置**：① 删 4 行空别名行；② `RESULT_TEAM_NAME_MAP` 补 5 条映射（沃尔夫斯堡→沃夫斯堡、达姆施塔特→达姆施塔、布里斯托尔城→布城、奥斯陆KFUM→奥斯KFUM、卡塔尔亚足→卡塔尔23）；③ `calc_engine` 新增 `_odds_richness` + 同编号择行保护；④ `_local_prepare.py` SCHEDULE 去重 + ODDS 键容错；⑤ 重跑引擎 A + 报告。
**结果**：001 43.8%→64.7%、003 42.8%→47.9%、004 46.7%→65.6%、012 39.7%→51.7%，4.1 全部有让球盘；引擎 B 与市场比分盘头条 12/14 一致。落盘 gh-pages `fc155d5`、master `9711c15`。
**引擎 B 配置复核**：1248 场含比分盘 → 生产 Top1 16.43% > 换市场隐含λ 14.90%；λ总/市场λ总 中位 0.981（无偏）→ 参数已最优，勿再调。
**下次排查要点**：`matches_data.json` 行数 > 实际场次 = 别名行污染；`_calc_result.json` 某场 `rq` 为空同理。修完必须**重跑步骤 1→4**（让球来自引擎 A、比分盘与评级是引擎 B 的输入）。

## 2026-09-18（晚：三引擎解耦重构，非流水线）
**用户需求**：重做一套按双方进球联合分布预测比分的引擎；现有引擎继续算胜平负、4.1 拆出「让球+判读」并去掉命中比分/双档；最终三套引擎互不影响。
**交付**：新建 `score_engine.py`（引擎 B，双变量泊松 λ3 + 主客分拆攻防评级 + 市场 1X2 反解分配 λ + 比分盘 70% 融合 + 2 万次蒙特卡洛）；`_gen_report.py` 拆 4.1/新增 4.2，原表顺延 4.3~4.6；引擎 A/C 未动。报告章节现为 4.1 胜负预测 / 4.2 比分预测 / 4.3 进球数 / 4.4 让球盘 / 4.5 冷门 / 4.6 大比分。
**关键数字**：引擎 B（2478 场 walk-forward）Top1 13.88% / Top3 34.26% / ±1球 66.18% / 1X2 51.61%；参数 `half_life=120,k_shrink=4,opp_adj=1,score_w=0.50,lam3=0.08,tau关,market_mix=0.70,max_goal=8,mc_n=20000,league_eb_k=40`。互不影响已实测（改 B 的参数只动 4.2；改 C 的参数 4.1/4.2 都不动）。
**顺带修复**：`results_history` 235 文件主客整体反序 → `dedup_results_history.py --apply --no-net` 修复（4635→3104，主胜 42.6%/平 26.3%/客胜 31.2%）。
**落盘**：gh-pages `66ed89f → e51ac27 → 562624d`（ls-remote 核验一致）；master `ed5735f`（`tools/prediction/score_engine.py`）。线上报告 200，红线 grep 为空。
**复用要点**：① 公开页「今日比分精选」表的「命中比分/双档」列属引擎 C，**不是**要删的 4.1 列，勿误删；② 引擎 B 的 `market_dist()` 只取 0:0~5:5，务必排除「胜其他/平其他/负其他」；③ 用户明确要求**不要反复提示比分准确率上限**；④ 临时脚本 `_fit_score_engine.py`/`_bt_rows2.json` 留工作盘做离线 A/B。

## 2026-09-18（晚：准确率质疑专项诊断，非流水线）
**触发**：用户问「最近有预测对的么？算法是不是有问题？平均 3 场都预测不到？必须改良」。
**结论**：非故障。近 10 天方向 92/152=60.5%（长期 51.2%）、单点 11.8%（长期 15.1%）、双档 15.8%（长期 24.0%）；单点每天期望本就只有 2.3 场。近 10 天偏低是因该时段极端高比分（3.31 球/场 vs 长期 2.86）。
**证据**：1X2 校准 ±3pp 内；比分自称/实际吻合（长期 15.2% vs 15.1%）；2478 场回测里模型 51.21% ≈ 市场去水 51.94%。8 组改良尝试（市场权重/平局权重/λ 缩放/象限限制/非平局优先/爆冷过滤/选取目标）全部 ≤ 现状 → 不做任何参数改动。
**交付**：`diag_2026-09-18.html` 诊断报告（present_files）、新增 `daily_diag.py`、保留 `_bt_rows.json`。未改引擎/发布页；扩覆盖方案待用户选。
**复用要点**：回测可在 `<repo>/tools/prediction/` 放 `calc_engine.py`+`_bt.py` 后 cwd=repo 根跑（约 25 秒/次，`BT_MARKET_W` 可覆盖市场权重），跑完删 `tools/`。

## 2026-09-18（常规流水线）
**结果**：全链跑通，gh-pages `752a0fc → 46feb0f`（ls-remote 核验），线上报告/复盘页均 200。
- 当日 14 场（提取 18 场含队名变体行），冷启动未见异常 → 档数按非冷启动算。链路标记齐全（Platt n=2020、MARKET_BLEND_PROB ON、SCORE_ALIGN ON、路线图全在）。步骤0b `[DEDUP-ALIGN]` 照例生效（235/243）。
- 复盘 2026-09-17：方向 7/11=64%、单点 9%、双档 9%、λ偏差 -0.30 球/场（λ偏差连续两日 >0.2？09-16 为 -0.07，09-17 为 -0.30 —— 单日超阈，暂不触发重拟合，继续观察）。
- DRIFT_MONITOR 报 `league_baselines` 漂移（德乙 50%/韩职 16.7%/荷甲 15.4%）→ 引擎自提示离线重拟合 market_calib/Platt，已在回复中告知用户。
- 4.6 优化：13 天，base=best → 保持默认（仅 `_meta` 刷新，已提交）。
- rebase 冲突 3 个数据文件（index.html/odds_data.json/results_data.json），按 `git checkout --theirs` 取本地新数据一次通过。
- 首次 curl 线上 404 属 Pages 部署延迟，等 45 秒后全部 200。
- 已先按要求精简 MEMORY.md（原文件超 3000 字符被截断注入）。

## 2026-09-17（下午追加：选取口径修复）
**触发**：用户反馈「两档命中率太差，有没有按历史重算」。
**结论**：优化器每天都在跑，但回放**自写排序且不排冷启动** → 与生产不是同一算法（4/12 天选出场次不同），且 λ 门槛网格只到 2.0（真实改善在 2.4~3.2）→ 必然天天报「保持默认」。
**修复**：`_optimize_selection` 改调 `SA.rank_pk/SA.rank_bold`；`bd_lambda_min` 语义改「λ 达标优先」（未达标 −1000 让位，档位不塌缩）；网格放宽。→ **采纳 bd_lambda_min=3.0**（目标 16.25→28.75）。比分精选保持默认（12 天 31.9%，已优于 ~20.5% 基准）。
**真命中率参考（12 天第一档）**：比分精选 23/72=31.9%（含双档）；大胆档 5/48=10.4% → 修后 14.6%、命中日 3/12→6/12。
**落盘**：gh-pages `4844b06`；master `e2ce110`（新增 `tools/prediction/selection_algo.py` 正本）。线上 200 已核验。

**❗今日新踩的坑（下次务必照做）**
- `git rebase` 会因远端 force-update 后的 reflog 走 `--fork-point` 取到陈旧基点（曾致 247 提交误重放 + 卡冲突）→ **一律 `git rebase --no-fork-point <ls-remote 真实SHA>`**；推 `git push origin HEAD:refs/heads/gh-pages`。
- `origin/*` remote-tracking ref 会被并发会话覆写（本次被写回 b119ac2）→ 基点只信 `git ls-remote`。
- worktree 在并发下 admin 目录会消失 → 先 `git worktree prune`，用 `git worktree add --detach <path> <真实SHA>`。
- `bd_tuple` 必须保持 **2 元组**（`_gen_report.py` 用 `(-x[0], -x[1])` + `_is_cold(x[2])` 解包），返回 3 元组会连环崩。
- ⚠️ 报告「前日回顾」是按**当前**调参重算的，不是当日实发口径；调参后历史回顾数字会跟着变（读数字别当发布记录）。

## 2026-09-17（上午·常规流水线）

**结果**：全链跑通，gh-pages `a6aab19 → b25d7fe`（ls-remote 核验），线上报告/复盘页均 200。
- 当日 11 场、冷启动 2 场 → 1 档（比分精选 6 / 大胆档 4）。链路标记齐全（市场混合/SCORE_ALIGN/Platt n=2010）。
- 复盘 2026-09-16：方向 8/16=50%、单点 12%、双档 6%、λ偏差 -0.07。
- 4.6 优化：12 天，base=best → 保持默认（仅 `_meta` 刷新，已提交）。
- 步骤0b `[DEDUP-ALIGN]` 生效（235/242 文件），归档污染照例复发并自愈。

**本次新学到的操作要点（下次照做）**
- 远端 gh-pages 可能已有外部数据提交（本次 a6aab19「data: 自动更新赔率+赛果」）→ **先 `git fetch origin gh-pages` + `git rebase -X theirs origin/gh-pages`**（`-X theirs` 在 rebase 语义下=优先本地新数据，可无冲突自动解决数据文件；远端独有改动如 version.txt 会被保留）。本次一次通过，无需 reset --hard 重跑全链。
- 校验链路标记时，chain 里市场混合的**实际文案是「市场混合(」**（内含「80%概率混合(总量守恒)」），不是「市场概率混合(」；判据按「市场混合(」+「比分矩阵对齐发布1X2」两条。
- 提交用 `git add -u` + 显式 `git add predictions/<date>`，避免把工作盘大量 `_` 前缀临时文件（未忽略、真 untracked）一并入库。

## 2026-09-16（首录）
**任务**：比分精选/大胆档改「分档展示 + 倍数递增 + 独立计算 + 每日自动优化」。

**做了什么**
- `_gen_report.py`：两档改为分档选择。常量 `TIER_PK=6`（比分精选每档）、`TIER_BD=4`（大胆档每档）；**档数规则 = 以 10 场为基准 1 档、每多 8 场加 1 档**（`N_TIER_BASE=10`、`N_TIER_STEP=8`、`TIER_MAX=5`，按非冷启动场次数算）：10→1档(6/4)、18→2档(12/8)、26→3档(18/12)、34→4档(24/16)、42→5档(30/20)。代码支持任意 N 档（每档前插「第N档」分隔行，切片不足则该档不出现）。
  - 两档独立排序：比分精选 = 命中比分概率 × λ质量系数（低 λ 更准）+ 1:1 退化降权；大胆档 = max(极限档概率, 量级档概率)，弃用旧的「量级与头条总进球差」口径。
  - 第一档取质量最高的 6/4（准确率优先），第二档取次优增量；表格内插「第二档」分隔行。前日回顾复用同一套分档排序。
- 新增 `_optimize_selection.py`：**每日步骤 4.6（跑在 `gen_review.py` 之后）**。回放历史 pred_snapshot + 实际赛果，网格搜索质量旋钮，改善≥0.3pp 才采纳、可用天数<5 保留默认，写 `selection_tuning.json`（被报告读取）。

**验证**：今日 17 场<20 → 只出第一档 6/4；临时把阈值降到 10 复测得 12/8 + 分隔行（倍数递增正确），已还原。红线 grep 为空。首跑优化器：11 天历史无改善 → 保持默认（预期内）。

**落盘**：gh-pages `2049ec8 → 0de7375`（ls-remote 核验）。线上报告 / selection_tuning.json 均 200。

**待办/注意**
- `_gen_report.py`、`_optimize_selection.py` 为 `_` 前缀被 gitignore 忽略，只在工作盘；master 当前**无** `tools/prediction/` 目录 → 改这两个脚本只需重跑报告 + 推 gh-pages。
  - ⚠️ 已过时（2026-09-18 起）：master `tools/prediction/` 已是全部脚本正本（`gen_report.py`/`optimize_selection.py` 等，去 `_` 前缀）。改脚本必须两处同步。
- 每日跑完 `gen_review.py` 后记得执行 `_optimize_selection.py`，否则选取参数不会随复盘进化。
- 若用户觉得「比赛很多」的门槛 20 场偏高/偏低，调 `N_TIER2` 即可；要第三档则同时提 `TIER_MAX`。

## 2026-09-19（14:00 常规流水线）
**结果**：全链跑通，30 场（赔率 30/30）。gh-pages `8e17078 → 13d93da → 9e3d1ca`（ls-remote 核验），线上报告/复盘/selection_tuning 均 200，红线 grep 为空。
- 步骤0 `[DEDUP-ALIGN]` 生效（235/244）；无陈旧 batch 文件；matches_data 无别名行（防护正常）。
- 复盘 09-18：方向 7/14=50%、单点 14%、双档 29%、λ偏差 -0.09（阈值内）。
- 4.6：比分精选保持默认；**大胆档采纳 bd_min_total 2→3**（30.71→32.50），重跑报告+提交。
- DRIFT 连续第 2 日 league_baselines 漂移（德乙/韩职/荷甲）→ 回复中提示离线重拟合。

**❗新踩坑（下次照做）**
- `git rebase --no-fork-point <SHA> origin/gh-pages` 带第二参数会把 HEAD detached 到 origin 做空操作、本地提交不动 → **rebase 时不带第二个参数**，在 gh-pages 上 `git rebase --no-fork-point <SHA>`。
- 本地曾出现外部作业（Trae Bot 13:52）的未推送提交 a0bbeab（同日早版报告+odds），与远端分叉致 rebase 冲突 → 处置=`reset --hard <云端SHA>` + `git checkout <本地好提交> -- .` + 单提交推。**但严禁 `git add -A`**——本次把 2147 个 `_` 临时文件/备份/pycache 误入裤，靠二次 `git rm -r --cached`（保留 predictions/2026-09-19、odds_history、results_history 五项）清理（9e3d1ca）。提交永远 `git add -u` + 显式 add。
- MEMORY.md 已精简至约 3000 字符（此前超限被截断）。

## 2026-09-19（20:30 头条比分口径改造，非流水线）
**触发**：用户「连续12场预测1:1？？？」→「我不需要这种数学概率，我不要这种众数分布」。
**结论**：众数口径结构性退化（两队 λ 同落 [1,2) → 首选恒 1:1，长期占 56%），已改为**倾向象限内优选**。
- 唯一实现 `score_engine.headline_reorder(top, gap=5.0, dir_key)`；`DEFAULT.head_gap=5.0`。规则：众数为平局比分且领先「倾向象限内最高概率比分」<5pp → 顺延；倾向=平局保留 1:1。**直接重排 top_scores 位次**，故报告 4.2 列、SA.hit_pick、SA.band_scores 全部自动跟随（无需改 _gen_report/selection_algo）。
- 实测（2478 场，probe 已入 master `headline_rule_probe.py`）：象限+gap5 = **15.58%**、1:1→24%（众数 15.13%/56%）；gap6 15.05、gap7 14.57、gap10 13.44 → 取 5。纯非平局顺延(gap5) 15.54% 但 36% 场次与倾向矛盾 → 弃用。
- ❗坑：`_calc_engine.py` 自己重建快照 top_scores（不经引擎 B），必须在该处也调用同一函数（`_headline_rank(top, dir_key)`，dir_key 取引擎 A 倾向），否则报告变了、快照没变。
- 今日效果：1:1 26/30 → 5/30。落盘 gh-pages `d12fe5b→fba2ce1`、master `7f1d7d0→f3f7c96→b58204b`。
- ❗并发作业提示：master 与 gh-pages 都有外部自动化在推（master 出现 09-19 09:19 数据提交、gh-pages 被推到 d12fe5b）→ 推送前必须重新 `ls-remote` 取真实 SHA 并 fetch（本地 tracking ref 会滞后，直接 rebase 会报 invalid upstream）。

## 2026-09-19（21:00 修复「比分列颠倒」，非流水线）
**触发**：用户「你把可能比分1和2颠倒了一下？？？1:1都在比分2里显示了」。
**根因**：20:30 改造时**直接重排了 `top_scores` 位次**，使「可能比分1/2」不再是概率降序（001 场 11.7% 在左、12.0% 在右）。
**定稿口径（勿回退）**：
- `top_scores` **恒为联合分布纯概率降序**（口径事实）；首选另存 `headline`（快照字段）/`SA.headline_pick(cells, direction_key(m))` 现算。规则实现唯一 = `score_engine.headline_reorder`（gap=5.0）。
- 双档 = **除头条外概率最高的两个**（`SA.band_scores`）。
- 报告 4.2 列：`可能比分1/可能比分2` → `比分预测` + `比分双档`；卡片「命中比分」→「比分预测」文案同步。
**实测（新增探针，已入 master tools/prediction/）**：
- `band_rule_probe.py`（2478 场）：象限内排序 首选14.21/双档15.78/前三29.98 ≪ 纯概率 15.13/24.01/39.14 → 象限口径**不可**用于比分列/双档。
- `pk_head_probe.py`（回放 225 场，复用 `_optimize_selection` 回放）：比分精选榜头条改同口径后 头条 11.11%→8.89%、双档 17.33%→19.56%、**并集不变 28.44%**、1:1 63%→14%。
**今日效果**：1:1 占比 4.2 首选 26/30→1/30；比分精选榜 18/18→6/18；大胆档 0/4。
**连带**：口径变更后重跑 4.6，`selection_tuning.json` 采纳 pk（`pk_degen_down` 0.85→1.0、caps 3.4→3.0）与 bd（`bd_total_shift` -1→0）。
**落盘**：gh-pages `6883217→d38d942`；master `b58204b→43be6da`。
**❗踩坑**：
- master 副本是 **CRLF**，逐段替换式同步必须先按行尾归一，否则锚点 0 命中（本次已改为自动识别）。
- GitHub Pages **CDN 会返回旧缓存**（本次拿到另一作业的 V3.3 版报告）→ 核验线上务必带 `?v=$(date +%s)` 破缓存，否则会误判成「没生效/被覆盖」。
- 并发作业（Trae Bot）也在写同一个 `predictions/<date>/index.html`，推送前照例先 `ls-remote` 取真实 SHA。

## 2026-09-19（22:00 大胆档档数 + 串关前日回顾，非流水线）
**触发**：用户「1 大胆档没按比赛数量灵活增数量。2 串关推荐下加前日回顾。」
**修复1（档数）**：`rank_bold` 原按「精选占位后剩余池」自算档数（30 场→剩 12→num_tiers=1→仅 4 场），与报告文案自相矛盾。改 `split_boards` 统一按**当日全部非冷启动场次**算档数并传给两榜（rank_pk/rank_bold 新增 `n_tiers` 形参，默认 None 保持旧行为，故所有探针不受影响）。效果 30 场：精选 18（不变）、大胆 4→11（3 档 4+4+3）。4.6 优化器只评第一档 → 无需重跑。
**新增2（前日回顾）**：报告「五、核心策略」的串关推荐下方新增 `📅 前日回顾`（`_gen_report._build_parlay_recap()`，占位符 `<!--RECAP_PARLAY-->`）：解析**昨日已发布 index.html** 的串关表（方向/信心/冷门）逐腿核对赛果（`_lookup_actual`），逐腿 ✅/❌ + 实际比分，整组「✅ 全中 / ❌ 挂 N 腿 / ⏳ 待赛果」，末行给「共 N 组、全中 M 组 + 当日单场战绩（复用 `gen_review.day_rows/tally`）」。**刻意读昨日 HTML 而非重算**：口径迭代不污染历史串关回顾；昨日无报告/无串关表时输出说明行。
**落盘**：gh-pages `e7a40b6→2b68ac3`；master `43be6da→15aefde`。红线 grep 空；线上 472315 字符已复核。
**❗踩坑**：`_gen_report.py` 的词组拼接易出「方向串关串关 A」类重复 → 标签直接用昨日原表组名（方向串关/信心串关/冷门串关 + A-D），不要再手工拼「串关」。MEMORY.md 二次超限（4315→已压至 ~3.1k）。

## 2026-09-20（19:45 修复第六节繁体字，非流水线）
**触发**：用户「六、当日赛事联赛形势里面还是繁体字」。
**根因**：`_fetch_league_data.py` 简体字段（name_zh/season_zh/note_zh）设计上用 opencc(t2s) 生成，运行环境无 opencc → 静默回退繁体直出。
**修法（不引入 opencc 依赖）**：`_league_match.py` 新增 `_TRAD2SIMP` 字表 + `ALIAS_REV`（ALIAS 反查，港译还原大陆译名：拿玻里→那不勒斯、巴塞隆拿→巴萨）+ `to_simp()`；fetch 回退改调 `LM.to_simp`。顺带补 23+ 条 ALIAS（勒沃库森→利華古遜、马赛→馬賽、尼斯→奈斯、富勒姆→富咸、波尔图→波圖等），队名匹配 31/54→51/54（米亚尔比 7M 瑞超榜无此队，宁缺勿错；韩职无数据源）。
**连带修复**：此前「排名—」的队（亚特兰大/町田泽维/柏太阳神等）因 ALIAS 补齐而出现真实排名。
**落盘**：gh-pages `2cf82f2`、master `272b9f4`（league_match.py 直接 cp + fetch_league_data.py CRLF 锚点行级替换）。线上破缓存核验繁体关键词全 0。
**❗要点**：① master fetch_league_data.py 是**混合行尾**文件（CRLF 为主、个别 LF），锚点替换必须按行 splitlines(keepends=True) 定位；② rebase 若报 untracked 会覆盖（本次 odds_history/results_history 单文件），先备份移走再 rebase（备份在 _backup_20260920/）；③ 以后新增 7M 队名映射一律加 `_league_match.ALIAS`（展示名自动经 ALIAS_REV 反转为简体名，匹配与显示一处维护）。

## 2026-09-21（比分引擎口径收口，非流水线）
**结果**：master `0f66b3b → 96c1ecb`（ls-remote 核验，快进）；**gh-pages 无需改动**。
- 关键认知：`_calc_engine.py`/`_gen_report.py` 等 root `_` 脚本在 **gh-pages 并未跟踪**，其正本只在 master `tools/prediction/` → 改这类脚本只同步 master，不必推 gh-pages（gh-pages 仅跟踪 score_engine.py/selection_algo.py/score_pick_optimize.py 三个 root .py）。
- 本次修两处：① 头条落位的候选格改走**引擎B**（新增 `_headline_cells`，调用点 `_apply_headline_plan(out,TODAY,raw)`），此前用引擎A自己的比分矩阵 → 实测 3 场里 1 场首选分歧；② 卡片文案去「方向倾向内的首选比分」，并启用此前**从未渲染**的死变量 `hm_mark`（跨象限提示）。
- 操作要点（已入 MEMORY.md）：`origin/*` 本地跟踪引用会滞后（origin/master 停在 3b855cd 而真实是 0f66b3b）→ 取正本必须 `git show $(git ls-remote origin <br>|cut -f1):路径`；推 master 用 worktree，路径**必须写 `C:/...`**（写 `/c/...` 会被建成 `C:\c\...`）。
- 报告「串关推荐」下方有「📅 前日回顾」（占位符 `<!--RECAP_PARLAY-->`），读**昨日已发布** index.html 逐腿核赛果（不重算 → 不受口径迭代影响）；`_gen_report.py` 的词组拼接易出重复标签，标签直接用昨日原表组名。
- 09-22 报告已按新口径本地重生成（3 场：周二002=2:1 12.5%、周二003=1:1 12.5%、周二004=2:1 11.3%），快照/4.2/卡片三处概率一致、红线 grep 空；**未发布**，交明日 14:00 流水线。

## 2026-10-22（14:00 常规流水线）— 全链跑通，13 场
**结果**：周四001–013（欧罗巴 x10 / 欧协联 x2 / 解放者杯 x1），赔率 13/13，无冷启动 → 1 档：比分精选 6、大胆档 4；串关 4 组。推送 gh-pages 后 ls-remote 核验通过；master 未动（c8a3bfc）。
- 步骤0 `[DEDUP-ALIGN]` 235/273；无陈旧 batch；赛果 3521 / ODDS 3435。步骤2：排名 0/13、新闻 0/13（_build_today_extras 旧口径），lineupstoday 12/13、赛马会 8/13、天气 6/13（在 _gen_report 内补齐）。
- 步骤3 Platt n=2360，标记齐全。DRIFT_MONITOR 报 league_baselines 漂移（亚冠精英/德乙/日联杯，非今日赛事）→ 回复已提示离线重拟合。
- 步骤4.5 复盘 10-21：方向 6/13=46%、单点 0、双档 1/13=8%、λ偏差 +0.31。近10日方向 61.1%、λ偏差符号翻转 → 未触发重拟合。
- 步骤4.6 **采纳新参数**（37 天：比分精选 58.38→59.19、大胆档 24.73→35.41；bd_min_total 3→2）→ 重跑报告、selection_tuning.json 入 report commit。
- 记忆：本次把 MEMORY.md 从 17.5k 精简重写至 ~11k（合并重复 Matlas 两节），已随 chore commit 入库。

## 2026-10-22（14:44 追加任务）— 欧协联接入 UEFA 官方积分榜
- 用户指定源 fr.uefa.com：本机直连恒超时（CDN），match.uefa.com 路径全 404，Sofascore/worldfootball/Wikipedia/Fox/腾讯(1-399 扫描) 全不可用 → **WebFetch 通道抓 www.uefa.com 官方页成功**（榜在 HTML 里，36 队全量）。
- 交付：uefa_standings.json + _fetch_uefa_standings.py（失败保留原文件；master 正本 fetch_uefa_standings.py）+ _gen_report.py 四级榜源链（7M→腾讯→Fox→UEFA）+ 欧协联分区配色/图例/关键线/赛制 note。逐场榜位验证：阿贾克斯25/亚特兰大4/摩纳哥9/弗赖堡7。
- 顺带修：腾讯法甲 ID 18→24（全扫描实证）。gh-pages d8f736a、master fbcdd6f 均核验。
- **后续运维**：uefa.com 直连大概率持续超时 → 欧协联有比赛的当日，用 WebFetch 抓官方页核对/更新 uefa_standings.json（脚本失败时文件不动，数据可能滞后一轮）。

## 2026-10-22（15:25 追加任务）— 半全场预测常态化
- 用户要求「进球数下方加半全场，模式与其他预测一致，后续都进行」。已固化：引擎 `htft_analysis`（半场λ=全场×0.45，独立泊松 9 格，纯模型），每场 `htft` 字段+快照追踪；报告卡片「半全场」行（top3+半场倾向）+ 4.3 表末列。
- 提交：gh-pages 73eb879、master b06d8e0（calc_engine.py 正本）。后续每日流水线自动包含，无需额外步骤。

## 2026-10-25（14:00 常规流水线 + matlas 同步）— 全链跑通，29 场
- 步骤0 `[DEDUP-ALIGN]` 235/276，ODDS 3498 / results 3577（新增 2）；gh-pages `fed4faf4 → 4c38db95`（ls-remote 核验，线上 200）。
- 29 场（周日001–029，赔率 29/29，冷启动 0）→ 3 档（精选 18 / 大胆 11）、串关 5 组；红线 grep 0。
- 复盘 10-24：方向 50%、单点 10%、双档 30%、λ偏差 +0.77（前日 -0.19，单日大幅翻转）。
- 4.6 保持默认（40 天，pk 59.00→59.75 / bd 24.25→34.12 已最优，旋钮逐字一致）。
- matlas：导入 46 交易日 / 670 场；**导入器有损**（历史日 injuries/weather/form_net/mood 被清空，本次 6 天/221 值），用外部补丁脚本从 HEAD 逐字段补回后再 build --strict（1195 文件、红线 0）与 publish（main 数据 `669a9f1d5`、产物 `05f8d8d10`）。
- 新坑记录：① `git show <未 fetch 的 master SHA>:路径` 会 fatal 且把目标文件截成 0 字节（本次 update_odds_net.py 被截，`git checkout --` 恢复；正解先 `git fetch origin master`）；② `_update_index.py` 日期常量写死，每日须先改。

## 2026-10-26（14:07 常规流水线 + matlas 同步）— 全链跑通，4 场
- 步骤0 `[DEDUP-ALIGN]` 235/277（结果 3605/ODDS 3497）；4 场（周一001–004 葡超/法乙/西甲/巴甲），赔率 4/4，冷启动 0 → 1 档（精选 6 / 大胆 4），串关 4 组（方向A/B + 信心A/B + 冷门A/B）。
- 链路标记齐全：Platt n=2432、MARKET_BLEND_PROB / SCORE_ALIGN / ON·生效 / ON·观察 全在；DRIFT 仅 league_baselines 漂移（亚冠精英/德乙/日联杯，非今日赛事）。
- 复盘 10-25：方向 14/29=48%、单点 14%、双档 31%、半全 34%、总进球 28%、λ偏差 +0.22。近 10 日方向 55.7%（不触发重拟合）；1X2 校准出现客胜低估 -5.8pp/主胜高估 +5.2pp，记为观察项。
- 4.6 优化：41 天回放，pk 59.27→60.00 / bd 25.37→33.29 但**旋钮逐字未变**（仅 _meta 刷新）→ 视为保持现有参数；因文件内容变更仍重跑一次报告并提交。
- gh-pages `5a52a738 → 798ff020`（ls-remote 核验；线上报告/复盘 200）。master 无需同步（今日未改引擎脚本）。
- **MEMORY.md 精简重写**：17.6k → ~11k，合并重复段（Matlas/记忆规则），随 report commit 入库。
- matlas：伤停 2 队/2 条、军情 1 场；盘口 73 场（新增 4 点）；导入 **47 交易日 / 674 场**；导入器仍有损（**215 格**：form_net 168 / injuries 22 / weather 21 / mood 4）→ 用外部脚本 `C:/Users/Jin/_matlas_tools/_restore_extras.py --apply` 从 HEAD 逐字段补回，复核 0 缺失；build --strict（1201 文件、红线 0）、publish 通过（main 数据 `460250cdb`、产物 `ef00e0aa4`）。
- **新坑**：① `publish.sh` 用 `git status --porcelain | grep -v '^.. data/'` 拦未提交改动 → **临时脚本不能留在 matlas 仓库内**（本次 `_restore_extras.py` 导致首次发布被拒），一律放 `C:/Users/Jin/_matlas_tools/`；② 用 heredoc 传 Python 时 `'\'` 会被 shell 吃掉一层 → 处理 Windows 路径反斜杠改用 `chr(92)` 或写文件；③ `git show HEAD:data/days\xxx.json` 用反斜杠路径会静默返回空 → 统一 `.replace(chr(92),'/')`。

## 2026-10-27（14:09 常规流水线 + matlas 同步）— 全链跑通，10 场
- 步骤0 `[DEDUP-ALIGN]` 235/278（赛果 3609 / ODDS 3520）；10 场（周二001–010，赔率 10/10，冷启动 0）→ 1 档（精选 6 / 大胆 4），串关 4 组；红线 grep 0。
- 链路标记：市场混合( ×10 / 比分矩阵对齐发布 1X2 ×10 / Platt n=2432；DRIFT 仅 league_baselines（亚冠精英/德乙/日联杯）。
- 复盘 10-26：方向 3/4=75%、单点 25%、双档 25%、半全 50%、总进球 75%、λ偏差 +0.01；近 10 日方向未触发重拟合。
- 4.6：41 天 pk 59.27→60.00 / bd 25.37→33.29，**旋钮逐字未变**（仅 tuned_at）→ 保持现有参数，因文件变更重跑报告并入库。
- 发布 gh-pages `e216967a → cd6ef412`（ls-remote 核验）；master 未动（135cbd6a）。
- matlas：伤停 0 队/军情 1 场、盘口新增 23 点；导入 48 日/684 场；restore dry-run 报 0 缺失故未 --apply；build --strict（1213 文件、红线 0）、publish main `e1c60768a` / 产物 `6c451cd0e`。
- 新坑：`import_jinbet.py` 并非每次都清历史 extras → restore 先 dry-run 再决定是否 --apply。`_update_index.py` 日期常量每日必改。

## 2026-10-28（14:19 常规流水线 + matlas 同步）— 全链跑通，17 场
- 步骤0 `[DEDUP-ALIGN]` 235/279（赛果 3619 / 归档 3521）；无陈旧 batch；master HEAD 已是 29f624f8（含 10-28 第二根治）。
- 17 场（周三001–017，赔率 17/17，冷启动 0；意甲5/英联赛杯4/亚冠精英2/其余各1）→ 1 档（精选 6 / 大胆 4），串关 4 组（方向A/B + 信心A/B + 冷门A/B）；红线 grep 0。
- 链路标记：Platt n=2454、市场概率混合已启用(V3.2) ×17、比分矩阵对齐发布 1X2 ×17、ON·生效/ON·观察 齐全；DRIFT 仅 league_baselines（亚冠精英/德乙/日联杯，非今日赛事）。
- 复盘 10-27：方向 8/10=80%、单点 0%、双档 10%、半全 40%、总进球 0%、λ偏差 **-1.76**；近 10 日方向 56.5% → 不触发重拟合（λ 属单日翻转，10-25 为 +0.77）。
- 4.6：42 天 pk 57.86→58.57 / bd 24.76→33.81，**旋钮逐字未变**（仅 _meta/tuned_at 变）→ 保持现有参数，因文件变更重跑报告并入库。
- 发布 gh-pages `870857ed → 9c9e11ee`，补 data commit 后 `→ db61750e`（均 ls-remote 核验；线上报告/复盘 200）。master 未动。
- matlas：军情抓取 **0 队/0 场**（今日多为杯赛/亚冠，7M 无覆盖）、盘口新增 17 点；导入 **49 日 / 701 场**（赛果 679）；restore dry-run 0 缺失未 --apply；build --strict（1233 文件、红线 0）、publish 产物 `a4a433767`。
- 新坑：① `_update_index.py` 日期常量每日必改（本次已改 10-28/周三/17 场/联赛分布）；② 首次 curl 线上今日报告 404 = GitHub Pages 构建滞后，约 1–2 分钟后 200，别误判成推送失败；③ 我误把步骤0第一条命令（--no-push）重复跑了一次，无害但浪费 1 分钟——顺序必须是 `--no-push` 然后 `--no-push --results-only`。
- MEMORY.md 16.7k → ~11k 精简重写，随 report commit 入库。

## 2026-10-29（14:03 常规流水线 + matlas 同步）— 全链跑通，7 场
- 步骤0 `[DEDUP-ALIGN]` 235/280（赛果 3636 / ODDS 3542）；无陈旧 batch；master HEAD `1c1abc52`。
- 7 场（周四001–007：亚冠乙/芬超/意甲x2/瑞超/英联赛杯/巴甲，赔率 7/7，冷启动 0）→ 1 档：比分精选 6 场（001–006）、**大胆档仅 1 场**（007；7 场里 6 场被精选占位后池内只剩 1）、串关 4 组（方向A/信心A/冷门A/B）；红线 grep 0。
- 链路：Platt n=2465（今日重拟合）、market_w_used 0.70~0.95、市场概率混合/比分矩阵对齐/ON·生效/ON·观察 齐全；DRIFT 仅 league_baselines（亚冠精英/德乙/日联杯，非今日赛事）。
- 复盘 10-28：方向 6/17=35%、单点 1/17=6%、双档 6/17=35%、半全 6%、总进球 18%、λ偏差 -0.11；近 10 日方向 51.4% → 不触发重拟合。
- 4.6：43 天 pk 57.91→58.60 / bd 25.47→34.30，**旋钮逐字未变**（仅 _meta/tuned_at）→ 保持现有参数，因文件变更重跑报告并入库。
- 发布 gh-pages `1aac05a7 → f1e3b894`（ls-remote 核验；线上报告/复盘均 200）。master 未动（今日无脚本改动）。
- matlas：伤停 0 队 / 军情 1 场、盘口新增 19 点（119 场）；导入 **50 日 / 708 场**（赛果 696）；restore dry-run 0 缺失未 --apply；build --strict（1241 文件、红线 0）、publish 产物 `aaebdf706`，main 数据提交（本地）`69d7dfe52`。
- 新坑：① 步骤0第一条（--no-push）连跑两次（无害但浪费，务必只跑一次）；② matlas `_restore_extras.py` 对**当日新增文件**会报 `Expecting value: line 1 column 1`（HEAD 无此文件）→ 正常 skip；③ `publish.sh` **只本地提交 main 不推送**，远端 main（`28105bfb1`）本地已领先 34 个数据提交属既有状态，勿手工推。

## 2026-10-30（14:11 常规流水线 + matlas 同步）— 全链跑通，12 场
- 步骤0 `[DEDUP-ALIGN]` 235/281（赛果 3643 / ODDS 3586）；12 场全部赔率到位，冷启动 0 → 1 档（精选 6 / 大胆 4），串关 4 组；红线 grep 0。
- 复盘 10-29：方向 4/7=57%、单点 0%、双档 2/7=29%、半全 4/7=57%、λ偏差 -0.46；近 10 日方向 50.3%（临界未破 50%）→ 不触发重拟合。
- 4.6：44 天 pk 57.95→58.86 / bd 24.89→33.52，旋钮逐字未变（仅 `_meta`）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `28f2aa17 → f1a0d665`（ls-remote 核验，线上报告/复盘 200）；master `5435745e → fb55db07`（补 fetch_weather 城市映射）。
- matlas：军情 4 场 / 伤停 2 队 6 条、盘口新增 54 点；导入 **51 日 / 720 场**（赛果 703）；restore dry-run 0 缺失未 --apply；build --strict（1257 文件、红线 0）、publish 产物 `31874f67f`，main 数据提交 `e1d554253`。
- 新坑：① master `tools/prediction/fetch_weather.py` 比本地旧，锚点替换会 MISS → 整文件覆盖即可（git 自动归一 CRLF）；② `_fetch_weather.py` 在 gh-pages **是**被跟踪的（与多数 `_` 脚本不同）；③ `_update_index.py` 日期/场次/联赛分布写死，每日先改。

## 2026-10-31（14:00 常规流水线 + matlas 同步）— 全链跑通，28 场
- 步骤0 `[DEDUP-ALIGN]` 235/282（赛果 3655 / ODDS 3605，本轮 0 新增）；无陈旧 batch；master HEAD `397919e8`。
- 28 场（周六001–028：英超7/德甲6/西甲4/意甲3/日职2 + 各1）赔率 28/28 → 3 档（精选 18 / 大胆 8 组内 3+3+... 实际精选 18、大胆档独立榜）；串关 5 组；红线 grep 0。
- 链路：Platt n=2507（重拟合）、市场概率混合/比分矩阵对齐/ON·生效/ON·观察 齐全；DRIFT 仅 league_baselines（亚冠精英/德乙/日联杯，非今日赛事）。
- 关键修正：`_fetch_weather.py` / `_fetch_referee.py` 都读 `_calc_result.json` 的 today → **必须在步骤3 之后跑**（2.6 顺序执行时会吃到昨日阵容）。本次补 11 队城市映射（冈山绿雉/仙台七夕/光州FC/麦克阿瑟/林肯城/沙尔克04/不来梅/考文垂/赫尔城/布伦特/腓特烈）→ 天气 28/28（此前 17/28）。
- 复盘 10-30：方向 7/12=58%、单点 3/12=25%、双档 0/12=0%、半全 4/12=33%、总进球 2/12=17%、λ偏差 -0.17；近 10 日方向未触发重拟合。
- 4.6：45 天 pk 58.22→59.11 / bd 25.56→32.78，旋钮逐字未变（仅 _meta）→ 保持现有参数，因文件变更重跑报告并入库。
- 发布 gh-pages `3d9d4ad3 → 29a39c30`（报告）→ `f4da7e02`（data/chore 补提交）；master `397919e8 → 65aa0463`（天气城市映射，整文件 cp 无冲突）。
- matlas：伤停 1 队/5 条、军情 3 场；盘口新增 58 点（167 场）；导入 **52 日 / 748 场**（赛果 715）；restore dry-run 报 12 格 odds_ticks → --apply 回填后复核 0；build --strict（1288 文件、红线 0）、publish 产物 `db72d394c`，main 数据 `daa47c2da`。

## 2026-11-01（14:16 常规流水线 + matlas 同步）— 全链跑通，25 场
- 步骤0 `[DEDUP-ALIGN]` 235/283（赛果 3683 本轮 0 新增 / ODDS 3606）；无陈旧 batch；master HEAD `08778416`。
- 25 场（周日001–025：意甲5/荷甲3/西甲3/日职2/韩职2/德甲2 + 各1）赔率 25/25、冷启动 0 → **2 档**（精选 12=6+6、大胆 8=4+4）；串关 方向A-C + 信心A-C + 冷门A-B；红线 grep 0。
- 链路：Platt n=2535（重拟合）、二级盘校准 n=6083、市场概率混合/比分矩阵对齐/ON·生效/ON·观察 齐全；DRIFT 未见新告警。
- 复盘 10-31：方向 17/28=61%、单点 7%、双档 14%、半全 50%、总进球 39%、λ偏差 **-0.02**；近 10 日方向未触发重拟合。
- 4.6：46 天 pk 56.96→57.83 / bd 25.00→33.26，**旋钮逐字未变**（仅 _meta）→ 保持现有参数，因文件变更重跑报告并入库。
- 发布 gh-pages `c4235aed → 7e24cf7e`（报告）→ `3b682817`（data：盘口时序/开赛时间/军情）；master `08778416 → 8a7d1e03`（fetch_weather 补 10 队城市映射，+9 行，整文件 cp 无删除）。
- 天气闭环：首跑 15/25，补 长崎/蔚山/首尔/兹沃勒/SBV/格罗宁根/赫塔费/弗洛西诺/维塞乌/新英格兰 后 **25/25**（今日 5 场需留意/恶劣）。
- matlas：伤停 0 队 0 条 / 军情 1 场、盘口新增 31 点（138 场、121 场 ≥2 点）；导入 **53 日 / 773 场**（赛果 743）；restore dry-run 28 格 odds_ticks（10-24 日）→ --apply 后复核 0；build --strict（1316 文件、红线 0）、publish 产物 `f5a5d4a7f`，main 数据 `d628eba41`。
- 备注：`_calc_result.json` 顶层 list、`pred_snapshot.json` 顶层 dict（键=matchNumStr）——写探针时别假设同一结构（本次踩了一次）。

## 2026-11-02（14:09 常规流水线 + matlas 同步）— 全链跑通，9 场
- 步骤0 `[DEDUP-ALIGN]` 235/284（赛果 3708，本轮 +1 / ODDS 3613）；无陈旧 batch；master HEAD `8389cf5c`。
- 9 场（周一001–009：意甲2/芬超1/瑞超1/法乙1/英超1/西甲1/葡超1/巴甲1），赔率 9/9、冷启动 0 → 1 档（精选 6=001/003/005/006/007/009、大胆 3=002/004/008）；串关 4 组（方向A/B + 信心A/B + 冷门A/B）；红线 grep 0。
- 链路：Platt n=2539（重拟合）、二级盘 n=6108、market_w_used 0.65~0.95、市场混合/比分矩阵对齐发布1X2/Kalman ON·生效、HEDGE ON·观察 齐全。
- 复盘 11-01：方向 14/25=56%、单点 3/25=12%、双档 8/25=32%、半全 8/25=32%、总进球 4/25=16%、λ偏差 +0.22。
- 4.6：47 天 pk 57.02→57.87 / bd 24.47→33.72，旋钮逐字未变（仅 _meta）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `13585131 → 869ff0e7`（报告）→ `6d450ce5`（data：盘口时序/开赛时间/军情）；master `8389cf5c → 18a99c83`（fetch_weather 补 5 队城市映射 +4 行）。
- 天气闭环：首跑 4/9，补 图尔库/哥德堡/巴黎(圣旺红星)/拉科鲁尼亚/布拉干萨保利斯塔 后 **9/9**（006、009 需留意）。
- matlas：伤停 0 队 0 条 / 军情 0 场（今日联赛 7M 无覆盖）、盘口新增 16 点（118 场、93 场 ≥2 点）；导入 **54 日 / 782 场**（赛果 768）；restore dry-run 28 格 odds_ticks → --apply 后复核 0；build --strict（1327 文件、红线 0）、publish 产物 `62bac72a4`，main 数据 `340516bcd`。
- 新坑：① 今日 9 场时「大胆档」文案写「第一档 4 场…共 3 场」自相矛盾（池内只剩 3），属既知展示瑕疵，非计算错误；② 香港赛马会简报 TimeoutExpired（不阻塞）。

## 2026-11-03（14:08 常规流水线 + matlas 同步）— 全链跑通，11 场
- 步骤0 `[DEDUP-ALIGN]` 235/285（赛果 3717 本轮 +0 / ODDS 3626）；无陈旧 batch；master HEAD `28dadfac`。
- 11 场（周二001–011：亚冠精英3 / 欧冠8），赔率 11/11、冷启动 0 → 1 档（精选 6=001/002/003/007/010/011、大胆 3=005/006/009）；串关 方向A/B + 信心A/B + 冷门A/B；红线 grep 0。
- 链路：Platt n=2548（重拟合）、市场概率混合/比分矩阵对齐发布 1X2/ON·生效/ON·观察 齐全；DRIFT 命中 league_baselines（亚冠精英 +80.65%，今日有 3 场亚冠）。
- 复盘 11-02：方向 6/9=67%、单点 1/9=11%、双档 3/9=33%、半全 2/9=22%、总进球 1/9=11%、λ偏差 **-0.78**；近 10 日方向 55.0% → 不触发重拟合。
- 4.6：48 天 pk 57.29→58.12 / bd 23.96→33.02，**旋钮逐字未变**（仅 _meta/tuned_at）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `a3a69f29 → 385c14a4`（报告）→ `cf21cbb9`（data：红彩/军情/开赛时间/盘口时序）；master `28dadfac → d26c6796`（fetch_weather 补纽喷气机/曼谷港务城市映射，+3 行）。
- **新坑（重要）：红彩 matchId 会指向旧场次** → 周二002 柏太阳神vs大田市民 的 matchId 2042496 返回的是「水户蜀葵vs山口雷诺」（编号还报 周六103）。脚本仅按 matchId 调接口、不校验队名，会把错误分析挂到当日卡上。已手工把 002 移入 `missing`，且**步骤0.3 的 _fetch_hongcai.py 重跑会重新写回**，matlas 环节后必须再次剔除（本次剔除两次）。
- 天气：首跑 9/11（缺纽喷气机/曼谷港务）→ 补 TEAM_CITY `Newcastle NSW`/`Bangkok` + stadium_geo 手写坐标（避免 Newcastle 命中英国）→ **11/11**，5 场恶劣（001/003/004/009/011）。
- 其他：红彩 10/11 场（002 剔除）；伤停 26 队、军情 0 队 0 条；裁判 21 场（今日多为欧战，无当日对阵命中）。
- matlas：盘口新增 21 点（127 场、110 场 ≥2 点）；导入 **55 日 / 793 场**（赛果 777）；restore dry-run 3 格 odds_ticks（10-26）→ --apply 后 0；build --strict（1339 文件、红线 0）；publish 产物 `e2f4af57b`，main 数据本地 `a915ade10`。

## 2026-11-04（14:19 常规流水线 + matlas 同步）— 全链跑通，12 场
- 步骤0 `[DEDUP-ALIGN]` 235/286（赛果 3728 本轮 +0 / ODDS 3628）；无陈旧 batch；master HEAD `4c622557`。
- 12 场（周三001–012：欧冠 7 / 亚冠精英 2 / 欧罗巴 1 / 英冠 1），赔率 12/12、冷启动 0 → 1 档（精选 6=002/003/006/008/011/012、大胆 4=004/005/009/010）；串关 方向A/B + 信心A/B + 冷门A/B；红线 grep 0。
- 链路：Platt n=2564、市场概率混合/比分矩阵对齐发布 1X2/ON·生效/ON·观察 齐全；DRIFT 仅 league_baselines。
- 复盘 11-03：方向 9/11=82%、单点 0%、双档 2/11=18%、半全 6/11=55%、总进球 1/11=9%、λ偏差 -0.19；近 10 日方向正常，不触发重拟合。
- 4.6：49 天 pk 57.14→57.96 / bd 24.90→32.35，**旋钮逐字未变**（仅 _meta/tuned_at）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `fbd353e9 → 8382bda3`（ls-remote 核验，线上报告/复盘 200）；master `4c622557 → c6dc81a9`（fetch_weather 补浦项/布里兰/斯拉维亚/布城 + 多特蒙德别名）。
- 天气闭环：首跑 7/12，补 4 队映射 + `多特蒙德` 别名后 **12/12**（002 需留意、004 恶劣）。
- 红彩：11/12 场；**周三012 布城vs狼队 matchId 2042517 又指向旧场次**（返回 相模原SC vs 北九州，编号周六104）→ 两次剔除（报告前 + matlas 前），`_fetch_hongcai.py` 重跑必写回。周三003 队名正确但内容为空（统计0/伤停0/分析0）。
- matlas：伤停 0 队 / 军情 0 场（今日全为欧战，7M 无覆盖）；盘口新增 13 点（120 场、113 场 ≥2 点）；导入 **56 日 / 805 场**（赛果 788）；restore 9 格 odds_ticks（10-27）→ --apply 后复核 0；build --strict（1352 文件、红线 0）、publish 产物 `360994686`，main 数据 `d5abc56a4`。

## 2026-11-05（14:18 常规流水线 + matlas 同步）— 全链跑通，13 场
- 步骤0 `[DEDUP-ALIGN]` 235/287（赛果 3740 本轮 0 新增 / ODDS 3655）；无陈旧 batch；master HEAD `82729dca`。
- 13 场（周四001–013：欧罗巴 10 / 欧协联 1 / 亚冠乙 1 / 巴甲 1），赔率 13/13、冷启动 0 → 1 档（精选 6=001/003/007/008/011/013、大胆 4=002/004/005/010）；串关 方向A/B + 信心A/B + 冷门A/B；红线 grep 0。
- 链路：Platt n=2570（今日重拟合）、market_w_used 0.88~0.95、市场混合/比分矩阵对齐发布1X2/ON·生效/ON·观察 齐全；DRIFT 仅 league_baselines（亚冠精英/日联赛杯/德乙，非今日赛事）。
- 复盘 11-04：方向 7/12=58%、单点 1/12=8%、双档 2/12=17%、半全 3/12=25%、总进球 3/12=25%、λ偏差 **-0.71**；近 10 日方向未触发重拟合。
- 4.6：50 天 pk 57.20→58.20 / bd 24.40→32.80，**旋钮逐字未变**（仅 _meta）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `40faf8f1 → c18f1fa1`（报告）→ `3bd824a6`（data：红彩/军情/盘口时序/开赛时间）；master `82729dca → 314783b0`（fetch_weather 补布斯巴达/奈梅亨/特拉布宗城市映射，+2 行）。ls-remote 核验，线上报告/复盘 200。
- 天气闭环：首跑 10/13（缺布斯巴达/奈梅亨/特拉布宗）→ 补映射后 **13/13**（007、013 恶劣，005 需留意）。
- 红彩：13/13 场全部队名一致（**本次无 matchId 错配**），但仅 008、013 有实质内容，其余 11 场欧战统计/伤停/分析全 0。
- 裁判 24 场均为旧赛事（今日欧战无当日对阵命中）；伤停 30 队（德甲/荷甲源，今日无对应球队）；H2H 0/13、排名 0/13（欧战无 7M 榜单）；Fox 欧罗巴榜首抓 406、重试成功已写入。
- matlas：伤停 0 队 / 军情 0 场（7M 无欧战覆盖）；盘口新增 26 点（128 场、107 场 ≥2 点）；导入 **57 日 / 818 场**（赛果 800）；restore 17 格 odds_ticks（10-28）→ --apply 后复核 0；build --strict（1369 文件、红线 0）、publish 产物 `f51d38f3a`，main 数据 `854b19252`。

## 2026-11-06（14:08 常规流水线 + matlas 同步）— 全链跑通，14 场
- 步骤0 `[DEDUP-ALIGN]` 235/288（赛果 3753 本轮 +1 / ODDS 3691）；无陈旧 batch；master HEAD `e1535902`。
- 14 场（周五001–014：五大联赛各 1 + 澳超/德乙/瑞超/法乙/荷甲/荷乙/英冠/葡超/巴甲 各 1），赔率 14/14、冷启动 0 → 1 档（精选 6=001/006/008/010/013/014、大胆 4=003/004/009/012）；串关 方向A/B + 信心A/B + 冷门A/B；红线 grep 0。
- 链路：Platt n=2581（今日重拟合）、market_w_used 0.78~0.95、市场混合/比分矩阵对齐发布1X2/Kalman ON·生效、HEDGE ON·观察 齐全；DRIFT 仅 league_baselines（亚冠精英/日联赛杯/德乙，非今日赛事）。
- 复盘 11-05：方向 6/13=46%、单点 1/13=8%、双档 3/13=23%、半全 5/13=38%、总进球 2/13=15%、λ偏差 **+0.27**；近 10 日方向 58.3%（144 场）→ 不触发重拟合。
- 4.6：51 天 pk 57.06→58.04 / bd 25.00→33.53，旋钮逐字未变（仅 _meta/tuned_at）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `a0c352b5 → 39dc10df`（报告）→ `9550218a`（data：红彩/军情/盘口时序/开赛时间）；master `e1535902 → 56622bbe`（fetch_weather 补 9 队城市映射，+7 行）。ls-remote 核验，线上报告/复盘/索引均 200。
- 天气闭环：首跑 5/14（缺 9 队）→ 补 悉尼FC/不伦瑞克/哈马比/威廉二世/奥斯/威尼斯/德比郡/法马利康/维多利亚 后 **14/14**（008/010/011/013 需留意）。
- 红彩：14/14 全部队名一致（**无 matchId 错配**）、14 场统计 10 项齐全、伤停与分析均有内容（013 伤停 0+0）。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 7 队/16 条、5 场；盘口新增 48 点（155 场、155 场 ≥2 点）；开赛时间 14/14；裁判 22 场（当日对阵命中 4 场）。
- matlas：导入 **58 日 / 832 场**（赛果 813）；restore 7 格 odds_ticks（10-29）→ --apply 后复核 0；build --strict（1388 文件、红线 0）、publish 产物 `fbafaf54e`。
- 备注：`_update_index.py` 日期/场次/联赛分布仍写死，每日先改（今日 11-06/周五/14 场/14 联赛各 1）。

## 2026-11-07（12:00 常规流水线 + matlas 同步）— 全链跑通，30 场；matlas 发布被源码护栏拦下
- 步骤0 `[DEDUP-ALIGN]` 235/289（赛果 3767 本轮 +1 / ODDS 3717 回填 0）；无陈旧 batch；master HEAD `55a96ce7`。
- 30 场（日职2/日乙1/韩职1/澳超1/英超4/英冠2/西甲3/意甲4/德甲5/挪超1/荷甲1/瑞超1/法甲1/葡超1/巴西杯1/美职1），赔率 29/30（018 挪超克里斯蒂缺）、冷启动 0 → 3 档（精选 18=004/015/019/022/025/027 + 007/009/017/021/026/029 + 002/006/013/016/018/023；大胆 12=012/020/024/030 + 001/011/014/028 + 003/005/008/010）；串关 方向/信心/冷门 各 A/B/C；红线 grep 0。
- 链路：Platt n=2609（重拟合）、市场概率混合/比分矩阵对齐发布1X2/ON·生效/ON·观察 齐全；DRIFT 命中 league_baselines（亚冠精英/日联赛杯/德乙，非今日赛事）。
- 复盘 11-06：方向 9/14=64%、单点 0%、双档 3/14=21%、半全 4/14=29%、总进球 2/14=14%、λ偏差 -0.14；近 10 日方向正常，不触发重拟合。
- 4.6：52 天 pk 57.12→58.08 / bd 24.52→33.94，旋钮逐字未变（仅 _meta/tuned_at/holdout）→ 保持现有参数，文件变更故重跑报告并入库。
- 发布 gh-pages `cedc3afa → c6b64c6c`（报告）→ `3c4b6aa7`（chore 记忆压缩）；master `55a96ce7 → b09ceec5`（fetch_weather 补 12 队城市映射 tools/prediction/fetch_weather.py，+10 行）。ls-remote 核验，线上报告/复盘/索引均 200。
- 天气闭环：首跑 18/30（缺 12 队）→ 补映射后 **30/30**（029 恶劣）。
- 红彩：30/30 全部队名一致（仅 020「福图纳vs特尔斯达」对应赛程简称「斯达」，属别名非错配）；统计 10 项 24 场、伤停/分析多数有内容，017/018/021/030 为 0。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 1 场（7M 覆盖不足）；盘口新增 58 点（167 场全 ≥2 点）；开赛时间 85 场（当日 32）；裁判 19 场（当日对阵命中 0）。
- matlas：导入 **59 日 / 862 场**（赛果 827）；squads 新抓 6 联赛（跳过 20）；enrich 注入 squad 28/30；restore_extras 11 格 odds_ticks（10-30）→ --apply 后复核 0；build --strict（1421 文件、红线 0、槽位 16=已接线 14）。
- **新坑（阻塞发布）**：matlas main 有未提交的源码 WIP（squads 功能：models/pages/layout/config/seo/slots + README/SLOTS + 新增 fetch_squads/enrich_squads），`publish.sh` 的「data/ 以外改动」护栏直接拒绝发布 → 本次站点未更新。规则禁止自动化在 main 提交或改源码 → 需人工提交源码后再发布（或授权自动化提交）。只回填 data/ 的 restore/squads 产物仍留在工作区，未推 main。
- MEMORY.md 触发截断 → 已压缩去重（16.4KB → 14.4KB，合并流水线/推送/布局/赛前信息等重复表述）。
- 补记（12:15，用户「处理一下」授权后已解阻）：matlas 源码分两次提交 `7c8680969`+`902915ee5` 并推 main；build --strict 通过，publish gh-pages `bc8c08918 → 3b419a03a`，线上单场页含「球员情报」。另修 `_restore_extras.py` 写盘格式（compact → indent=1）以消除全量 diff 噪声。

## 2026-11-08（12:00 常规流水线 + matlas 同步）— 全链跑通，30 场
- 步骤0 `[DEDUP-ALIGN]` 235/290（赛果 3796 本轮 0 新增 / ODDS 3715 回填 0）；无陈旧 batch；master HEAD `2c52030f`。
- 30 场（意甲5/西甲5/英超4/德甲3/日职2/韩职2/荷甲2/法甲2/澳超1/芬超1/挪超1/瑞超1/葡超1），赔率 30/30、冷启动 0 → 3 档（精选 18=005/008/011/015/024/025 + 007/012/017/020/027/028 + 001/003/004/019/022/026；大胆 12=010/013/014/018 + 006/016/021/030 + 002/009/023/029）；串关 方向A-C + 信心A-C + 冷门A-C 共 9 组；红线 grep 0。
- 链路：Platt n=3796（重拟合）、market_w 0.78~0.95、市场混合/比分矩阵对齐发布1X2/ON·生效/ON·观察 齐全；DRIFT 仅 league_baselines（亚冠精英/日联赛杯/德乙，非今日赛事）。
- 复盘 11-07：方向 15/29=52%、单点 4/29=14%、双档 12/29=41%、半全 8/29=28%、总进球 11/29=38%、λ偏差 **+0.41**；近 10 日方向正常，不触发重拟合。
- 4.6：53 天 pk 57.36→58.49 / bd 25.38→34.34，**旋钮逐字未变**（仅 `_meta/tuned_at`）→ 保持现有参数；旋钮未变故未重跑报告，selection_tuning.json 仍随报告 commit 入库。
- 发布 gh-pages `3146c612 → 10c7ae10`（报告+复盘+参数）→ `5eef14b3`（红彩/军情/盘口时序/开赛时间）→ `ce75b999`（记忆）；master `2c52030f → fae03fec`（fetch_weather 补 9 队城市映射，+4 行）。ls-remote 核验，线上报告/复盘 200。
- 天气闭环：首跑 21/30（缺阿德莱德/江原FC/库奥皮奥/特罗姆瑟/蒙扎/索尔纳/勒芒/弗赖堡/国际米兰）→ 补 TEAM_CITY 后 **30/30**（002/005/010 恶劣）。
- 红彩：30/30 全采到，**无 matchId 错配**（仅 008「国际图尔/国际图」别名差异）；统计 10 项 30 场、伤停与分析均有内容。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 2 队 6 条 / 4 场；盘口新增 30 点（140 场全 ≥2 点）；开赛时间 29/30；裁判 24 篇（无当日对阵命中）；阵容 30 场（站点覆盖 21 场）；赛马会简报 19/30 场 88 条。
- matlas：导入 **60 日 / 892 场**（赛果 856）；restore 27 格 odds_ticks（10-31）→ --apply 后复核 0；squads 新抓 6 / 跳过 20、enrich 注入 69 场；build --strict（1453 文件、红线 0、槽位 16=已接线 14）；publish 产物 `a1fe33be3`、main 同步 `a45e022fc`；线上 `/matlas/days/2026-11-08.html` 首次 404→约 1 分钟后 200（Pages 构建滞后，非失败）。
- MEMORY.md 二次压缩 16.2KB → 13.5KB（8604 字符）。

## 2026-11-10（12:00 常规流水线 + matlas 同步）— 2 场英锦标赛（国际比赛日薄赛程），全链跑通
- 步骤0：先 `git fetch origin master` 再 `git show <SHA>:update_odds_net.py`（未 fetch 时 fatal 且把本地文件截成 0 字节，已复现）；3410 行 / `变更判定`=3；`[DEDUP-ALIGN]` 235/292、赛果 3826 条 0 新增；无陈旧 batch；master HEAD `8dfaf73f`。
- 2 场（周二001 伯顿vs诺茨郡、周二002 布罗姆利vs米尔顿，均英锦标赛，赔率 2/2）→ 1 档但 002 判冷启动（H2H 0 场、近期 0/1）→ 比分精选 1 场（001：1-1、双档 1-0+0-1、80% 覆盖、1★）、大胆档 0 场、串关 0 组（场次不足）。
- 链路：market_w 0.88、市场混合(88%概率混合)/比分矩阵对齐发布1X2/Platt 齐全；ON·生效/ON·观察 见 stdout；DRIFT 仍 league_baselines（亚冠精英/日联赛杯/德乙，非今日）。
- 新增渲染兜底（`_gen_report.py`，gh-pages 已跟踪）：串关/大胆档为空时落一行 muted 说明，避免公开页只有表头的空表。
- 复盘：昨日（11-09）无快照 → 按规则跳过；11-08 复盘（方向 57%/双档 17%/λ +0.08）仍在 `predictions/2026-11-09/`。近 10 日不触发重拟合。
- 4.6：54 天 pk 57.41→58.33 / bd 25.93→34.72，旋钮逐字未变（仅 `_meta`）→ 保持默认，重跑报告并入库。
- 发布 gh-pages `4b5b3c0d → 77780214`（报告）→ `8e25f581`（红彩/军情/盘口/开赛时间）→ `826925fb`（空态兜底）；master `8dfaf73f → 44968b1e`（fetch_weather 补伯顿/布罗姆利城市映射）。线上报告/复盘/索引/matlas 当日页全 200。
- 天气：首跑 0/2 → 补映射后 2/2（002 恶劣）。红彩 2/2 无错配（统计 10 项、伤停 1+4 / 2+3、分析 2+2 / 3+5）。军情 0 场、盘口 +8 点（115 场）、开赛时间当日 0（英锦标赛属次日，kickoff 由 hongcai 兜底）、裁判 25 篇无当日命中、联赛榜英锦标赛无 7M 映射 → 0 联赛。
- matlas：导入 61 日 / 894 场 / 赛果 886；restore 31 格 odds_ticks（11-01）→ --apply 后复核 0；build --strict（1458 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `48d52d96 → 0c5ce193c`、main `e789c2609 → d55b6c3e2`。
- 备注：`_update_index.py` 日期/场次/联赛分布仍写死，每日先改（今日 11-10/周二/2 场/英锦标赛2）。

## 2026-11-11（12:00 常规流水线 + matlas 同步）— 全链跑通，6 场
- 步骤0：先 fetch 再 `git show 44968b1e:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/293、赛果 3828 条 0 新增；无陈旧 batch；master HEAD `44968b1e`。
- 6 场（周三001–004 日联赛杯、005–006 英锦标赛），赔率 5/6（005 谢周三vs阿克宁顿行在 ODDS 去重时被判空赔率移除）→ 1 档、比分精选 4 场（001/002/003/004）、**大胆档 0 场**、串关 0 组（可串场次不足，两条串关表落 muted 说明）；红线 grep 0。
- 链路：市场混合(88%概率混合)/Platt校准(平22.3%→27.2%)/比分矩阵对齐发布1X2 齐全；calib labeled_samples 3828；ON·生效/ON·观察 齐全；DRIFT 命中 league_baselines，其中**日联赛杯 +78.57%（今日赛事）**。
- 复盘 11-10（2 场）：方向 1/2=50%、单点 1/2=50%、双档 0/2=0%、半全 50%、总进球 0%、λ偏差 **-0.58**；近 10 日方向 58.4%（173 场）、1X2 平局仍高估 +5.4pp → 不触发重拟合。
- 4.6：54 天 pk 57.41→58.33 / bd 25.93→34.72，旋钮逐字未变（仅 `_meta.tuned_at`）→ 保持默认；**旋钮未变故未重跑报告**（11-08 同例）。
- 发布 gh-pages `78fd2415 → 556e4e38`（报告+复盘+参数+当日数据一次性提交）；master `44968b1e → 6ed09258`（fetch_weather 补谢周三/巴恩斯利）。线上报告/复盘/索引 200。
- 天气：首跑 4/6（缺谢周三/巴恩斯利）→ 补 TEAM_CITY Sheffield/Barnsley 后 6/6。红彩 6/6 无错配（005 统计10+伤停6/5+分析5/4、006 10+3/4+2/3；001–004 日联赛杯全 0 项）；伤停 30 队（德甲16/荷甲14，今日无对应）；军情 0 队/0 场；盘口 +11 点（109 场全 ≥2 点）；开赛时间当日 6；裁判 22 篇无当日命中；联赛榜 0（日联赛杯/英锦标赛无 7M 映射），QQ/Fox 榜单照常刷新。
- matlas：导入 **62 日 / 900 场 / 赛果 888**；restore 10 格 odds_ticks（11-03）→ --apply 后复核 0；build --strict（1469 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `7470e960b → 95156cb1d`、main `15155ee87 → 2860e0d60`；当日页首次 503 → 约 45s 后 200。

## 2026-11-14（12:00 常规流水线 + matlas 同步）— 全链跑通，16 场（欧国联/国际赛日）
- 步骤0：先 `git fetch origin master` 再 `git show ec8dcbd4:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 受影响 235/296（备份 `_hist_backup_2026-11-14`）、赛果 3849→3851 新增 2；无陈旧 batch；master HEAD `ec8dcbd4`。
- 16 场（欧国联6/荷乙4/日乙2/国际赛2/巴甲2），赔率 15/16（015 米拉索尔vs米竞技缺）→ 1 档：精选 6=006/007/011/013/015/016，大胆 4=002/005/010/012；串关 方向A/B + 信心A/B + 冷门A/B 共 4 组（方向2+比分2）；红线 grep 0。
- 链路：Platt n=3851、市场混合(78%概率混合)/比分矩阵对齐发布1X2 齐全；ON·生效/ON·观察 齐全；头条口径变更 9 场；DRIFT 仍 league_baselines（亚冠精英/日联赛杯/德乙，非今日赛事）。
- 复盘 11-13（11 场）：方向 7/11=64%、单点 0%、双档 2/11=18%、半全 6/11=55%、总进球 2/11=18%、λ偏差 **-0.67**；近 10 日方向 59.7%（134 场）、1X2 平局 +2.0pp/客胜 -3.3pp → 不触发重拟合，但近 4 日 |λ|>0.2 且方向交替（-0.58/-0.69/+0.41/-0.67）列为观察项。
- 4.6：57 天 pk 57.63→58.33 / bd 25.70→33.42，**旋钮有变**：`pk_lambda_caps[2]` 3.0→3.6、`pk_degen_down` 0.9→0.8（holdout 20.26→26.84 同向改善）→ 采纳新参数，重跑报告并随 commit 入库。
- 发布 gh-pages `057dbda3 → 872d57de`（报告+复盘+天气映射+参数）→ `555d137a`（红彩/军情/盘口时序/开赛时间）；master `ec8dcbd4 → 8743662a`（fetch_weather 补 14 队城市映射 +5 行）。ls-remote 核验；线上报告/复盘/索引 200。
- 天气闭环：首跑 0/16（14 队无映射 + 002/005 SSL 握手超时）→ 补 湘南海洋Hiratsuka/罗达JC Kerkrade/瓦尔韦克/阿尔梅勒/米拉索尔Mirassol/沙佩科恩斯Chapeco + 国家队 日本Tokyo/中国Beijing/格鲁吉亚Tbilisi/挪威Oslo/奥地利Vienna/瑞典Stockholm/罗马尼亚Bucharest/葡萄牙Lisbon → 6/16 → SSL 重试 3 次后 **16/16**（015 需留意、016 恶劣）。**SSL 超时是暂态，重跑即可，别急着改映射。**
- 红彩：16/16 采到但 **周六012 错配**（红彩「伯格纳塞vs方寿IF」≠ 赛程「瑞典vs波黑」）→ 移入 missing，最终 15/16；步骤2.6 与 matlas 环节各跑一次 `_fetch_hongcai.py`，**每次跑完都要重新核队名并清 012**，否则错配会带进 matlas。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 2 队 11 条 / 0 场；盘口新增 21 点（102 场全 ≥2 点）；开赛时间 38 场（当日 16 全覆盖，001/002 13:00 已开赛）；裁判 12 篇无当日对阵命中；联赛榜仅 巴甲/日乙/荷乙（国际赛/欧国联无 7M 映射），QQ 六榜正常、Fox 406。
- matlas：导入 **65 日 / 933 场**（赛果 911）；restore dry-run 16 格（11-06 odds_ticks 14 + odds_full 2）→ --apply 后复核 0；`2026-11-14.json` 在 restore 里报 `skip ... Expecting value` 属正常（当日新文件尚未进 git HEAD，脚本读的是已提交版本）；build --strict（1514 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `4aef603cb → ada20767b`、main `df70d95b3 → cb3917a3e`；当日页首次 404 → 约 2 分钟后 200（Pages 构建滞后）。
- 备注：`_update_index.py` 硬编码仍每日先改（今日 11-14/周六/16 场/欧国联6/荷乙4/日乙2/国际赛2/巴甲2）。

## 2026-11-15（12:00 常规流水线 + matlas 同步）— 全链跑通，11 场
- 步骤0：先 `git fetch origin master` 再 `git show 8db871f9:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/297、赛果 3866→3867（+1）、ODDS 回填 0；无陈旧 batch；master HEAD `8db871f9`。
- 11 场（欧国联6/日联赛杯4/荷乙1），赔率 11/11、冷启动 0 → 1 档：精选 6=001/005/006/007/009/010，大胆 4=002/003/004/011；串关 4 组（方向A/B + 信心A/B + 冷门A/B）；红线 grep 0。
- 链路：Platt n=2747、市场混合/比分矩阵对齐发布1X2/ON·生效/ON·观察 齐全；头条口径变更 8 场；DRIFT 仅 league_baselines（亚冠精英/日联赛杯/德乙，非今日）。
- 复盘 11-14（16 场）：方向 12/16=75%、单点 3/16=19%、双档 2/16=12%、半全 6/16=38%、总进球 3/16=19%、λ偏差 **-0.57**；近 10 日方向 59.7%（139 场）→ 不触发重拟合，λ 连续偏负列观察项。
- 4.6：58 天 pk 57.84→58.53 / bd 25.26→30.17，**旋钮有变**：`bd_total_shift` 0→-1、`bd_min_total` 2→3（holdout 20.26→30.53 同向改善）→ 采纳新参数，重跑报告并入库。已用「旧参重跑 + diff」验证参数确实影响大胆档（3-1/3-2 → 2-1/3-1），字符数恰好相同只是巧合。
- 发布 gh-pages `60154217 → cca5e755`（报告+复盘+参数+红彩/盘口/开赛时间/天气）；master `8db871f9 → 34c2b19e`（fetch_weather 补 7 队城市映射）。ls-remote 核验，线上报告/复盘/索引 200。
- 天气闭环：首跑 0/11（步骤3 前跑会读昨日 _calc_result，必须先跑步骤3）→ 补 马斯特里/拉脱维亚/塞浦路斯/芬兰/克罗地亚/西班牙/比利时 后 **11/11**（7 场恶劣，pop≥70% 或风≥35km/h）。
- 红彩：11/11 采到但 **周日011 错配**（红彩「利丁奥 vs 安斯基德」≠「比利时 vs 意大利」）→ 两次剔除（报告前 + matlas 前），最终 10/11；`_fetch_hongcai.py` 重跑必写回。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 0 队 0 条；盘口新增 10 点（79 场全 ≥2 点）；开赛时间 37 场（当日 11 全覆盖）；裁判 12 篇无当日对阵命中；联赛榜仅 荷乙（日联赛杯/欧国联无 7M 映射），QQ 六榜正常、Fox 解放者杯+欧罗巴正常。
- matlas：导入 **66 日 / 944 场 / 赛果 927**；restore dry-run 29 格（11-07 odds_ticks 26 + odds_full 3）→ --apply 后复核 0；squads 新抓 26 / 跳过 0、enrich 注入 11 场；build --strict（1527 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `cd904a6d6 → b9fec84eb`、main `3ad7846c4 → 675a2b628`；当日页首次 404 → 约 20s 后 200。

## 2026-11-16（12:00 常规流水线 + matlas 同步）— 全链跑通，8 场（欧国联专场）
- 步骤0：先 `git fetch origin master` 再 `git show 78f5451e:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/297（备份 `_hist_backup_2026-11-16`）、赛果 3878 条 0 新增、ODDS 回填 0；无陈旧 batch；master HEAD `78f5451e`。
- 8 场（周一001–008 全欧国联），赔率 8/8、冷启动 0 → 1 档：精选 6=001/003/004/005/007/008，大胆 2=002/006；串关 方向A/B + 信心A/B + 冷门A/B 共 4 组；红线 grep 0。
- 链路：Platt n=3878、market_w 全 0.95、市场混合(95%概率混合)/比分矩阵对齐发布1X2/ON·生效/ON·观察 齐全；头条口径变更 1 场（001）；DRIFT 仅 league_baselines（亚冠精英/日联赛杯/德乙，非今日）。
- 复盘 11-15（11 场）：方向 6/11=55%、单点 2/11=18%、双档 2/11=18%、半全 5/11=45%、总进球 2/11=18%、λ偏差 **-1.20**；近 10 日方向 59%+ 不触发重拟合，但 λ 已连续 5 日偏负（-0.58/-0.69/+0.41/-0.67/-0.57/-1.20）→ 观察项，未擅自重拟合。
- 4.6：59 天 pk 58.05→58.73 / bd 24.83→34.15，**旋钮有变**：`bd_total_shift` -1→0、`bd_min_total` 3→2（与 11-15 方向相反，说明这两个旋钮在 2/3 之间来回抖）→ 采纳、重跑报告并入库。护栏未放宽。
- 发布 gh-pages `c06d3a02 → b7815868`（报告+复盘+参数+天气映射）→ `afb3d69d`（红彩/盘口时序/开赛时间）；master `78f5451e → a3600075`（fetch_weather 补 8 支国家队主场映射 +5 行）。ls-remote 核验，线上报告/复盘 200。
- 天气闭环：首跑 0/8（8 队全无映射）→ 补 法罗群岛Torshavn/哈萨克Astana/爱沙尼亚Tallinn/冰岛Reykjavik/瑞士Basel/德国Berlin/北马其顿Skopje/希腊Athens → 首轮仍全 8 场 SSL handshake timeout，**连续重跑 1 次即 8/8**（005 恶劣、007 需留意）。
- 红彩：8/8 采到但 **周一007 错配**（红彩返回 2021 中超「广州城 vs 广州恒大」≠「北马其顿 vs 斯洛文尼」）→ 两次剔除（报告前 + matlas 前），最终 7/8，且 7 场统计/伤停/分析全 0 项（欧国联源覆盖空）。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 0 队 0 条；盘口新增 8 点（57 场全 ≥2 点）；开赛时间当日 6/8；裁判 12 篇无当日对阵命中；联赛榜 0（欧国联无 7M 映射），QQ 六榜正常、Fox 欧罗巴 406 / 解放者杯正常。
- matlas：import **67 日 / 952 场 / 赛果 938**；restore dry-run 32 格（11-08 odds_ticks 29 + odds_full 3）→ --apply 后复核 0；squads 新抓 6 / 跳过 20、enrich 注入（欧国联多队）；build --strict（1536 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `d636060f5 → adaa5547a`、main `7c4980c96 → 77305409c`；当日页首次 404 → 约 45s 后 200。
- 备注：仍每日先改 `_update_index.py` 的 DATE/WEEKDAY/MATCHES/LEAGUES 四元组（今日 2026-11-16/周一/8/欧国联8）。`bd_total_shift`/`bd_min_total` 连续两日反向抖动，若第三天再翻可考虑固定为长期较优值（2）避免报告口径日间跳变。

## 2026-11-17（12:00 常规流水线 + matlas 同步）— 全链跑通，10 场（国际赛4/欧国联6）
- 步骤0：先 `git fetch origin master` 再 `git show 0b683dd4:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` **首跑缺失** → 根因 `_flip_results_lib.py` 丢失（dedup_results_history.py 第 73 行 import，报 FileNotFoundError），从 `origin/master:tools/prediction/flip_results_lib.py`（163 行，`flip_entry` 接口一致）恢复并 `--selftest` 通过后重跑 → 235/298 受影响、备份 `_hist_backup_2026-11-17`；赛果 3886 条 0 新增、ODDS 回填 0。master HEAD `0b683dd4`。
- **新坑（重要）**：交付环境里 4 个 `_` 工作脚本同时消失 → `_build_today_extras.py` / `_fetch_league_data.py` / `_fetch_injuries.py` / `_fetch_lineups.py`，全部从 `origin/master:tools/prediction/<去下划线名>.py` 恢复；其中 fetch_league_data 的 `import league_match`（master 有无下划线正本、本地只有 `_league_match.py`）需加 try/except 兜底才能跑。opencc 未安装、走 league_match.to_simp 降级（每日如此，非故障）。
- 10 场：001/002/003/010 国际赛 + 004–009 欧国联；赔率 10/10（001 无胜平负，由比分盘反推 69.58/44.45/1.04，归一后客 96%，内部自洽非 bug）、冷启动 0 → 1 档：精选 6=001/003/007/008/009/010，大胆 3=004/005/006；串关 方向A/B + 信心A/B + 冷门A/B 共 6 行（方向 A 组合赔率 1.39/72.7%）；红线 grep 0。
- 链路：Platt n=3886、市场混合(95%概率混合)/比分矩阵对齐发布1X2/ON·生效/ON·观察 齐全；头条口径变更 7 场；DRIFT 命中 league_baselines（亚冠精英105%/日联赛杯79%/德乙50%，非今日赛事）。
- 复盘 11-16（8 场）：方向 7/8=**88%**、单点 1/8=12%、双档 4/8=**50%**、半全 5/8=62%、总进球 1/8=12%、λ偏差 **-0.03**；前日 6 组串关命中 2 组（方向 A/B 全中）。近 10 日方向正常，不触发重拟合，λ 已回正（连续偏负观察项解除）。
- 4.6：60 天 pk 58.42→59.08 / bd 24.42→33.58（holdout 19.25→28.25），**旋钮逐字未变**（仅 `_meta`）→ 保持现有参数；文件变更故重跑报告（输出 212497 字符逐字相同）并入库。
- 发布 gh-pages `3b31b70a → a918a086`（报告+复盘+参数）→ `7529a86b`（红彩/军情/盘口时序/开赛时间/天气/体彩榜/赛果归档对齐）；master `0b683dd4 → 509ee8d0`（fetch_weather 补 7 支国家队主场映射 +3 行）。线上报告/复盘/matlas 当日页均 200。
- 天气闭环：首跑 0/10（7 队无映射 + SSL handshake timeout）→ 补 波黑Sarajevo/波兰Warsaw/丹麦Copenhagen/威尔士Cardiff/匈牙利Budapest/爱尔兰Dublin/智利Santiago 后 8/10，**再重跑 1 次即 10/10**（001/003/005/007/008/010 恶劣）。
- 红彩：10/10 采到但 **周二005 错配**（红彩「赫格纳斯 vs IK多特」≠「波兰 vs 瑞典」）→ 两次剔除（报告前 + matlas 前），最终 9/10，且 9 场统计/伤停/分析几乎全 0 项（国际赛/欧国联源覆盖空）。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 0 队 0 条；盘口新增 9 点（66 场全 ≥2 点）；开赛时间当日 9；裁判 7 篇均旧赛事无当日命中；联赛榜 7M 0（国际赛/欧国联无映射）、体彩 49 项（含 国际赛 16 队/4 组、欧国联）。
- matlas：import **68 日 / 962 场 / 赛果 946**；restore dry-run 3 格 odds_full（11-11×2、11-14）→ --apply 后复核 0；squads 新抓 6 / 跳过 20、enrich 注入（欧国联多队）；build --strict（1548 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `58e87fdc6 → 8a0625068`、main `0185f4729 → 84ec80768`；当日页首次 404 → 约 1 分钟后 200。
- 备注：`_update_index.py` 硬编码仍每日先改（今日 2026-11-17/周二/10/国际赛4/欧国联6）。

## 2026-11-18（12:00 常规流水线 + matlas 同步）— 全链跑通，4 场（巴甲专场）
- 步骤0：先 `git fetch origin master` 再 `git show dd02ba36:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/299（备份 `_hist_backup_2026-11-18`）、赛果 3895→3896（+1）、ODDS 回填 0 新增/3713 更新；无陈旧 batch；master HEAD `dd02ba36`。
- 4 场（周三001–004 全巴甲），赔率 4/4、H2H 全 0（results_history 无这 4 组交锋）、排名 7M 0 队 → 冷启动 B✗ 全场 → 1 档：精选 4（001 1-1/002 2-0/003 1-1/004 1-1）、**大胆档 0 场**（落 muted 说明）；串关 3 组（方向A 002主胜×003主胜 1.94/47.3%、信心A 34.50/2.14%、冷门A 34.50/2.10%）；红线 grep 0。
- 链路：Platt（平局23.3%→28.0%）、市场混合(95%概率混合)/比分矩阵对齐发布1X2/Kalman/动态校准 齐全；头条口径变更 3 场（001/003/004 均 → 1:1）；DRIFT 仍 league_baselines（亚冠精英105%/日联赛杯64%/德乙50%，非今日赛事）。
- 复盘 11-17（10 场）：方向 5/10=**50%**、单点 1/10=10%、双档 2/10=20%、半全 2/10=20%、总进球 2/10=20%、λ偏差 **-0.40**；近 10 日方向 61.2%（129 场）、平局 +2.3pp/主胜 -2.3pp → 不触发重拟合，λ 连续 5 日偏负（-0.57/-0.57/-1.20/-0.03/-0.40）列观察项。
- 4.6：61 天 pk 58.44→58.93 / bd 25.49→33.36（holdout 21.5→32.75），**旋钮有变**：`pk_lambda_caps[2]` 3.6→3.2 → 采纳，重跑报告（字符数 141461 不变，属该 4 场未触边界，非未生效）并入库。
- 发布 gh-pages `99b9fa1e → aeaf00b0`（报告+复盘+参数+天气/体彩榜/赛果）→ `ea186354`（红彩/军情/盘口时序/开赛时间）；master `dd02ba36 → de7ab7dd`（fetch_weather 补 科里蒂巴/巴竞技 Curitiba +1 行）。ls-remote 核验，线上报告/复盘/索引/matlas 当日页全 200。
- 天气闭环：首跑 1/4（缺科里蒂巴映射 + 002/003 SSL 超时）→ 补 Curitiba 后重跑 **4/4**（001/003 恶劣、004 需留意）。
- 红彩：4/4 采到但 **周三002 错配**（红彩「斯德哥尔摩国际俱乐部 vs 安雪平」≠「弗拉门戈 vs 巴竞技」）→ 两次剔除（报告前 + matlas 前），最终 3/4；4 场统计/伤停/分析全 0 项（巴甲源覆盖空）。
- 情报：intel 3 篇 / 2 场（001 桑托斯国脚+罗德里戈复训、003 西多夫关注德佩），002/004 为 0。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 0 队 0 条；盘口 +8 点（72 场全 ≥2 点）；开赛时间当日 7；裁判 0 场（仅 1 篇欧国联法国vs土耳其，无当日命中）；**体彩 49 项无巴甲** → 第五节回退 7M（巴甲 20 队）。
- matlas：import **69 日 / 966 场 / 赛果 956**；restore dry-run 5 格（11-10 odds_ticks 2 + 11-11/11-14 odds_full 3）→ --apply 后复核 0；squads 新抓 6 / 跳过 20；build --strict（1553 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `c19aab6e0a → fca68c1e20`、main `fcd47e6ab3 → 792a2508fa`。
- 备注：`_update_index.py` 硬编码仍每日先改（今日 2026-11-18/周三/4/巴甲4）。`pk_lambda_caps[2]` 3.6↔3.2 已与 `bd_total_shift/bd_min_total` 同类抖动，若连续反向可考虑固定。

## 2026-11-19（12:00 常规流水线 + matlas 同步）— 全链跑通，4 场（巴甲2/美职2）
- 步骤0：先 `git fetch origin master` 再 `git show 9df478c8:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/300（备份 `_hist_backup_2026-11-19`）、赛果 3896→3900（+4，解析 66 场）、ODDS 回填 0 新增/3717 更新；无陈旧 batch；master HEAD `9df478c8`。
- ⚠️ 本次误跑 step0-1 三遍（多跑无害，SCHEDULE 按队名+编号去重，152 条/13 日无重复），但日志「新增 N 场到赛程」会逐次变大（19→81），**不代表脏数据**，判据只看最终 SCHEDULE 去重后条目。
- 4 场：001 维多利亚vs布拉干RB（**无赔率**，别名行 布拉干RB/布拉干蒂诺RB 两边 ODDS 均空，非去重 bug）、002 圣保罗vs弗鲁米嫩、003 奥兰多vs辛辛那提、004 西雅图vs盐湖城；赔率 3/4、H2H 仅 004 有 1 场 → 冷启动 B✗ 全场 → 1 档：精选 4 场全入选（001 0-1/002 1-1/003 1-1/004 1-1）、**大胆档 0 场**（落 muted 说明）；串关 2 组（方向A 1.80/27.1%、信心A 6.25/0.81%、冷门A 5.25/0.97%）；红线 grep 0。
- 链路：Platt n=2755、市场混合(80%概率混合)/比分矩阵对齐发布1X2/Kalman/动态校准 齐全；market_w 0.9458~0.95；头条口径变更 2 场（003/004→1:1）；`_calc_result.json` 本版**无 chain 键**（链路只能看 stdout，勿误判为缺失）；DRIFT 仅 league_baselines（亚冠精英105%/日联赛杯64%/德乙50%，非今日）。
- 复盘 11-18（4 场）：方向 3/4=75%、单点 0%、双档 1/4=25%、半全 2/4=50%、总进球 1/4=25%、λ偏差 **+0.94**；近 10 日方向 67/104=64.4%、平局 +4.2pp → 不触发重拟合；λ 连续多日正负交替（-0.57/-1.20/-0.03/-0.40/+0.94）列观察项。
- 4.6：61 天 pk 58.44→58.93 / bd 25.49→33.36（与 11-18 数字逐字相同，历史天数未增），**旋钮未变**（仅 `_meta.tuned_at`）→ 保持现有参数；文件变更故重跑报告（139157 字符不变）并入库。
- 发布 gh-pages `3e1f336f → 6ea9c8f6`（报告+复盘+参数+天气映射）→ `13e977e0`（红彩/军情/盘口时序/开赛时间）；master `9df478c8 → a69070b2`（fetch_weather 补 奥兰多Orlando/西雅图Seattle +3 行）。ls-remote 核验，线上报告/复盘/索引 200。
- 天气闭环：首跑 2/4（缺奥兰多、西雅图）→ 补映射 + CITY_ZH 中文名后 **4/4**（002/003 需留意）。
- 红彩：4/4 全采到且队名全一致（**无 matchId 错配**），统计 10 项、伤停/分析均有内容；步骤2.6 与 matlas 前各跑一次，两次复核均 OK。
- 情报：intel 1 篇 / 1 场（002 圣保罗总监支持主帅留任，887 字），001/003/004 为 0。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 0 队 0 场；盘口 +4 点（66 场全 ≥2 点）；开赛时间当日 4；裁判 0 场（仅 1 篇欧国联法国vs土耳其，无当日命中）；**体彩 49 项无巴甲** → 巴甲回退 7M、美职用体彩（报告两名源各 1 处）。
- matlas：import **70 日 / 970 场 / 赛果 960**（今日 4 场回填 0）；restore dry-run 8 格（11-11 odds_ticks 5 + odds_full 3、11-14 odds_full 1）→ --apply 后复核 0；squads 新抓 6 / 跳过 20、enrich 注入 6 场；build --strict（1558 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `ecf0e153ae → 43c4a70e8e`、main `787e453bb6 → 39918cdbe2`；当日页首次 404 → 约 45s 后 200。
- 备注：`_update_index.py` 硬编码仍每日先改（今日 2026-11-19/周四/4/巴甲2/美职2）；matlas main 今日另有其他作业的导入提交（`787e453bb6`），import 覆盖式更新无冲突。

## 2026-11-23（12:00 常规流水线 + matlas 同步）— 全链跑通，8 场（瑞超2/意甲1/法乙1/英超1/西甲1/巴甲1/美职1）
- 步骤0：先 `git fetch origin master` 再 `git show 92f7d740:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/304（备份 `_hist_backup_2026-11-23`）、赛果 3952 条 0 新增/0 更新、ODDS 回填 0 新增/3769 更新；无陈旧 batch；master HEAD `92f7d740`。
- 8 场：001 厄尔格里特vs卡尔马、002 哈马比vs哥德堡（1X2 由比分盘反推 1.24/8.32/13.92，源标注 odds._hda_src）、003 蒙扎vs佛罗伦萨、004 索肖vs敦刻尔克、005 布伦特vs埃弗顿、006 莱万特vs埃尔切、007 博塔弗戈vs圣保罗、008 圣路易城vs洛杉矶FC；赔率 8/8、H2H≥3 场 0/8、排名 3/8 → 冷启动 B✗ 全场 → 1 档：精选 6=001/002/003/005/006/008、大胆 2=004/007；串关 方向A（002主胜×001客胜 2.39/43.5%）+ 信心A/冷门A（34.80/1.79%）共「2 组」；红线 grep 0。
- 链路：Platt n=2792、HEDGE 模型 0.325/市场 0.675→当日市场权重 0.700、市场混合(80%概率混合)/比分矩阵对齐发布1X2/Kalman/动态校准 齐全；头条口径变更 5 场；DRIFT 仍 league_baselines（亚冠精英105%/日联赛杯80%/德乙50%，非今日赛事）。
- 复盘 11-22（18 场）：方向 10/18=**56%**、单点 0%、双档 2/18=**11%**、半全 4/18=22%、总进球 4/18=22%、λ偏差 **-1.25**；前日 6 组串关仅方向 B 全中。近 10 日方向 57.1%（112 场）、1X2 偏差 ≤1.7pp → 不触发重拟合，λ 连续偏负（-0.40/-1.25 等）列观察项。
- 4.6：64 天 pk 57.58→58.05 / bd 25.16→31.80（holdout 23.1→28.57 未动），**旋钮逐字未变**（仅 `_meta.tuned_at`）→ 保持现有参数；文件变更故重跑报告（300571 字符不变）并入库。
- 发布 gh-pages `a15a83c8 → 594516d1`（报告+复盘+参数+天气/体彩榜）→ `0cdb3fc3`（红彩/军情/盘口时序）；master `92f7d740 → 1f4e3731`（fetch_weather 补厄尔格里特/索肖/圣路易城 + CITY_ZH）。ls-remote 核验，线上报告/复盘/索引均 200。
- 天气闭环：首跑 5/8（缺厄尔格里特/索肖/圣路易城）→ 补 Gothenburg/Montbeliard/St. Louis 后 **8/8**（004 需留意、007 恶劣）。
- 红彩：8/8 全采到且全部有实质内容（统计 10 项、伤停/分析均有），仅 001「厄格里特↔厄尔格里特」别名差异，**无 matchId 错配**；步骤2.6 与 matlas 前各跑一次，两次复核均 OK。
- 情报：intel 8/8 场 48 条（每场 6 条，懂球帝源）。
- 其他：伤停 28 队（德甲14/荷甲14，今日无对应）；军情 2 队 30 条 / 2 场；盘口 +7 点（77 场全 ≥2 点）；开赛时间当日 7/8；裁判 9 篇无当日对阵命中；**体彩 49 项覆盖 6 联赛、无巴甲** → 巴甲回退 7M（报告 6 处「中国体育彩票」+ 1 处 7M）。
- matlas：import **74 日 / 1026 场 / 赛果 1012**；restore dry-run 2 格 odds_full（10-24、11-14）→ --apply 后复核 0；squads 新抓 6 / 跳过 20；build --strict（1701 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `329af62ad1 → 8c63fd24ce`、main `77bef4d13e → 76bddb3c92`；当日页首次 404 → 约 1 分钟后 200。
- 备注：`_update_index.py` 硬编码仍每日先改（今日 2026-11-23/周一/8/瑞超2+意甲+法乙+英超+西甲+巴甲+美职）。

## 2026-11-26（12:00 常规流水线 + matlas 同步）— 全链跑通，12 场（亚冠乙1/欧罗巴9/欧协联2）
- 步骤0：先 `git fetch origin master` 再 `git show 455edfa6:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 受影响 235/307（备份 `_hist_backup_2026-11-26`）、赛果 3982 条 0 新增 0 更新、ODDS 回填 0 新增/3799 更新；无陈旧 batch；master HEAD `455edfa6`。
- 12 场：001 淡宾尼士vs上海申花（亚冠乙）、002 萨迪纳摩vs勒沃库森、003 奥林匹亚vsAC米兰、004 比尔森vs本菲卡、005 塞尔塔vs伯恩茅斯、006 布斯巴达vs阿尔克马、007 水晶宫vs皇家社会、008 桑德兰vs比亚韦（1X2 由比分盘反推）、009 霍芬海姆vs格风暴、010 奈梅亨vs雷恩（以上欧罗巴）、011 弗赖堡vs特温特、012 布拉迪斯vs库奥皮奥（欧协联）；赔率 12/12、H2H≥3 场 0/12、排名 0/12 → 冷启动 B✗ 全场 → 1 档：精选 6=001/003/005/008/009/012，大胆 4=002/004/010/011；串关 方向A 1.54/56.5%、方向B 1.69/59.1%、信心A/B、冷门A/B 共 4 组（方向2+比分4）；红线 grep 0。
- 链路：Platt n=2807、HEDGE 模型 0.323/市场 0.677→当日市场权重 0.700、市场混合(95%概率混合)/比分矩阵对齐发布1X2/Kalman/动态校准 齐全（本版 `_calc_result.json` 仍无顶层 chain 键，须看单场 chain 或 stdout）；头条口径变更 7 场；DRIFT 仍 league_baselines（亚冠精英105%/日联赛杯80%/德乙50%，非今日）。
- 复盘 11-25（11 场）：方向 8/11=**73%**、单点 1/11=9%、双档 3/11=27%、半全 5/11=45%、总进球 4/11=36%、λ偏差 **+0.34**；前日 6 组串关命 2 组（方向 A/B 全中），大胆档 4 场全挂。λ 转正，观察项解除，不触发重拟合。
- 4.6：67 天 pk 57.84→58.28 / bd 24.85→31.19，**旋钮逐字未变**（仅 `_meta.tuned_at`/days_used）→ 保持现有参数；文件变更故重跑报告（仅时间戳差异）并入库。
- 发布 gh-pages `c2eb92a3 → e91bb4dd`（报告+复盘+参数+天气/体彩榜/红彩/情报/军情/盘口/开赛时间一次提交）；master `455edfa6 → 8b79f936`（fetch_weather 补淡宾尼士Singapore/奥林匹亚Ljubljana/比尔森Plzen）。ls-remote 核验，线上报告/复盘/matlas 当日页均 200。
- 天气闭环：首跑 9/12（缺淡宾尼士/奥林匹亚/比尔森）→ 补 3 队映射后 **12/12**（001/003/004/006/012 恶劣）。
- 红彩：首跑 11/12（003 SSL handshake timeout，重跑即补全）→ **12/12 全采到**，队名 12/12 全一致（无 matchId 错配）；统计 10 项 9 场（001/011/012 为 0 项），伤停/分析均有内容。
- 情报：intel **12/12 场 71 条**（懂球帝源，每场 4-6 条）；阵容站点覆盖 11/12 场；赛马会简报正常（opencc 缺失仍降级）。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 0 队 0 条；盘口 +10 点（86 场、72 场 ≥2 点）；开赛时间当日 10（001 18:00、其余**次日** 01:45/04:00）+ 次日 11；裁判 15 篇无当日对阵命中；7M 榜 0 联赛（亚冠乙/欧罗巴/欧协联无映射）→ 第五节全靠体彩 49 项（亚冠乙 8 组 + 欧罗巴 League Stage 37 队 + 欧协联 36 队，全部折叠卡）。
- matlas：import **77 日 / 1060 场 / 赛果 1042**（今日 12 场回填 0）；restore dry-run 1 格 odds_full（10-24-003）→ --apply 后复核 0；squads 新抓 6 / 跳过 20；build --strict（1743 文件、红线 0、槽位 16=已接线 14）；publish gh-pages `a938a4b44f`、main `d89be42aef`（含 CF Pages 部署 4055 文件）。
- 备注：`_update_index.py` 硬编码仍每日先改（今日 2026-11-26/周四/12/亚冠乙1+欧罗巴9+欧协联2）。

## 2026-11-29（12:00 常规流水线 + matlas 同步）— 全链跑通，23 场（英超5/意甲3/德甲3/法甲2/西甲2/韩职2/日乙1/日职1/荷甲1/瑞超1/葡超1/巴甲1）
- 步骤0：先 `git fetch origin master` 再 `git show f1388382:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/310（备份 `_hist_backup_2026-11-29`）、赛果 4027 条 0 新增 0 更新、ODDS 回填 0 新增/3844 更新；无陈旧 batch；master HEAD `f1388382`。
- 23 场、赔率 23/23、H2H≥3 场 4/23、排名 16/23 → **2 档**：精选 12=003/004/008/012/013/023 + 002/010/011/020/021/022，大胆 8=006/009/015/016 + 005/007/018/…；串关 6 组（方向 A 3.23/31.1%、方向 B 3.09/37.6%、信心 A 294.40/0.18%、信心 B 686.38/0.07%、冷门 A 435.00/0.12%、冷门 B 332.35/0.16%）；红线 grep 0。
- 链路：Platt n=4027、market_w 0.78、市场混合(78%概率混合)/比分矩阵对齐发布1X2/Kalman/动态校准 齐全；头条口径变更 13 场；DRIFT 仍 league_baselines（亚冠精英105%/日联赛杯80%/德乙50%，非今日）。
- 复盘 11-28（23 场）：方向 15/23=65%、单点 4/23=17%、双档 3/23=13%、半全 8/23=35%（双档 65%）、总进球 5/23=22%、λ偏差 **-0.37**；近 10 日方向正常，不触发重拟合。
- 4.6：70 天 pk 57.07→57.50 / bd 25.57→32.21（holdout 22.17→33.26），**旋钮逐字未变**（仅 `_meta`）→ 保持现有参数；文件变更故重跑报告（626947 字符逐字相同）并入库。
- 发布 gh-pages `03c8a7d7 → 8352fb78`（报告+复盘+参数+天气映射）→ `55b38fa1`（红彩/军情/盘口时序/开赛时间）；master `f1388382 → cbc9fc82`（fetch_weather 补仁川Incheon/海牙Den Haag/巴伦西亚Valencia/佐加顿斯Stockholm +5 行，用 worktree 只改 tools/prediction 单文件以免 CRLF 全量 diff）。ls-remote 核验，线上报告/复盘/索引/matlas 当日页均 200。
- 天气闭环：首跑 19/23（缺仁川联/海牙/巴伦西亚/佐加顿斯）→ 补 TEAM_CITY + CITY_ZH 后 **23/23**（014/018/019 恶劣、016/021/023 需留意）。
- 红彩：**23/23 全采到、队名 23/23 全一致（无 matchId 错配）**、统计 10 项 23 场、伤停/分析均有内容；步骤2.6 与 matlas 前各跑一次，两次复核均 0 错配。
- 情报：intel **23/23 场 138 条**（懂球帝）；阵容站点覆盖 16/23；赛马会简报正常（opencc 缺失仍降级）。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 5 场（lineupstoday 六联赛全 HTTPError，源站拒绝非脚本 bug）；盘口 +27 点（114 场、85 场 ≥2 点）；开赛时间当日 24；裁判 20 篇无当日对阵命中；体彩 49 项覆盖 11 联赛、**无巴甲** → 巴甲回退 7M（报告 10 处「中国体育彩票」+ 1 处 7M）。
- ⚠️ **新坑（重要）**：matlas/data/ 的 `hongcai.json`（停在 11-27）与 `odds_ticks.json`（停在 11-21）被 11:29 的定时同步作业漏更 → import 后单场页缺红彩/盘口曲线。修法：`cp jinbet/{hongcai,odds_ticks,intel}.json matlas/data/` 再重跑 `import_jinbet.py`（data 属数据非源码，可 cp；勿改 matlas 源码）。
- matlas：import **80 日 / 1117 场 / 赛果 1087**（今日 23 场回填 0）；restore dry-run 77 格 odds_ticks（11-14 等）→ --apply 后复核 0；build --strict（1806 文件、红线 0、槽位 16=已接线 14）；publish 产物 `b1a8219a7d`，main 由 publish 自动同步（另有 11:29 定时导入 `5e20536280`）。
- 备注：`_update_index.py` 已改为动态读 matches_data.json（日期/场次/联赛自动），**不必再每日手改四元组**——历史记忆里那条「仍写死」已过期。

## 2026-12-03（12:00 常规流水线 + matlas 同步）— 全链跑通，4 场（亚冠乙1/英超1/意大利杯1/荷兰杯1）
- 步骤0：`git show 63fe3195:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/314（备份 `_hist_backup_2026-12-03`）、赛果 4074 条 0 新增 0 更新、ODDS 回填 0 新增/3891 更新；无陈旧 batch；master HEAD `63fe3195` 全程未变。
- 4 场：001 阿德莱德vs巴吞联（1X2 由比分盘反推）、002 热刺vs富勒姆、003 尤文图斯vs萨索洛、004 阿贾克斯vs登博思；赔率 4/4、H2H≥3 场 1/4、排名 1/4 → 冷启动 B✗ 3 场 → 1 档：比分精选 3=002 1-1/003 2-0/004 3-0（001 未入选），**大胆档 0 场**；串关 方向A 1.91/46.6% + 信心A 40.30/1.71% + 冷门A 44.95/1.74%；红线 grep 0。
- 链路：5 关键词各 4/4（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准）；头条口径变更 4 场；DRIFT 仍 league_baselines（亚冠精英111%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-02（11 场）：方向 7/11=**64%**、单点 5/11=45%、双档 4/11=36%、半全 3/11=27%（双档 45%）、总进球 5/11=45%、λ偏差 **+0.05**；前日串关 方向 A/B 全中、信心 B 全中、冷门 A 挂。不触发重拟合。
- 4.6：74 天 pk 57.77→58.18 / bd 25.34→30.47（holdout 20.21→28.96），**旋钮逐字未变**（仅 `_meta.tuned_at`）→ 保持现有参数；文件变更故重跑报告（166634 字符不变）并入库。
- 发布 gh-pages `d81f3b5a → a94117e9`（报告+复盘+参数+红彩/情报/天气/裁判/体彩榜/赛果）；master 无脚本改动未推。⚠️ rebase 冲突：index.html/odds_data.json（云端 02:14 自动作业）取本地新值（count 3512 vs 3510）；未跟踪 `odds_history/2026-11-25.json` 挡住 rebase，先移走再变基。ls-remote 核验，线上报告/复盘/索引均 200。
- 天气：首跑即 **4/4**（未补任何映射，罕见）；裁判 26 篇无当日对阵命中；伤停 26 队（德甲12/荷甲14）；军情 0 场（lineupstoday 英超 HTTPError）；盘口 +3 点（92 场、67 场 ≥2 点）。
- 红彩：**4/4 全采到、队名全一致（无 matchId 错配）**；仅 002 统计 10 项、002/003 伤停与赛前分析有内容，001/004 为空（亚冠乙/荷兰杯源覆盖空）。步骤2.6 与 matlas 前各跑一次，两次均 OK。
- 情报：intel **4/4 场 22 条**（懂球帝，4/6/6/6）。
- matlas：先 cp 12 份当日 json 到 data/（hongcai/intel/odds_ticks/weather/referee/results_data 等）→ import **84 日 / 1145 场 / 赛果 1134**；restore dry-run 0 缺失（12-03 文件读取被 skip，但 extras 实测齐全：intel 22、weather 4/4、injuries 3 场、referee 1 场、odds_ticks 001/002/003 有点、004 为 0）；build --strict（1846 文件、红线 0、槽位 16=已接线 14）；publish 产物 `472efa5ce8`，CF 部署成功。`fetch_squads/enrich_squads` 已不在仓库根（改走 player-rankings），跳过。
- 坑：rebase 中 `--ours` 是 upstream 侧，保本地必须 `--theirs`；`git show X > /c/tmp/f` 在本机 bash 静默失败，改用管道；`python -c` 内联中文与 UTF-8 文件比对会全不匹配，链路核验用 `grep -o` 计数。

## 2026-12-04（12:00 常规流水线 + matlas 同步）— 全链跑通，10 场（日职/德乙/挪超/荷甲/荷乙/德甲/意甲/法甲/英冠/西甲 各1）
- 步骤0：`git fetch origin master` 后 `git show 76128866:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/315（备份 `_hist_backup_2026-12-04`）、赛果 4078 条 0 新增 0 更新、ODDS 回填 0 新增/3895 更新；无陈旧 batch；master HEAD `76128866`。
- 10 场：001 东京FCvs川崎前锋(1X2 由比分盘反推)、002 比勒费vs德累斯顿、003 莫尔德vs维京、004 斯达vs格罗宁根、005 奥斯vs阿尔梅勒、006 拜仁vs帕德博恩、007 博洛尼亚vs罗马、008 图卢兹vs巴黎圣曼、009 谢菲联vs西汉姆联、010 阿拉维斯vs西班牙人；赔率 10/10、H2H≥3 场仅 1/10（007）、排名 0/10 → 冷启动 B✗ 9 场 → 1 档：比分精选 6=001/002/005/006/009/010，大胆档 4=003/004/007/008；串关 6 组（方向 A 2.42/39.2%、方向 B 1.87/54.9%、信心 A/B、冷门 A/B）；红线 grep 0。
- 链路：5 关键词各 10/10（市场混合/比分矩阵对齐发布1X2/Platt/Kalman/动态校准）；市场混合 80%（总量守恒）；头条口径变更 4 场（002/003/009/010→1:1）；DRIFT 仍 league_baselines（亚冠精英111%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-03（4 场）：方向 2/4=**50%**、单点 1/4=25%、双档 1/4=25%、半全 2/4=50%、总进球 2/4=50%、λ偏差 **-0.72**；前日 6 组串关全挂（方向 A/B 各挂 1 腿）。近 10 日方向 57.6%（118 场）、1X2 主胜 -7.2pp/客胜 +4.5pp → 不触发重拟合。
- 4.6：74 天 pk 57.77→58.18 / bd 25.34→30.47（与 12-03 数字逐字相同），**旋钮逐字未变**（仅 `_meta.tuned_at`）→ 保持现有参数；文件变更故重跑报告（301969 字符不变）并入库。
- 发布 gh-pages `51153fff → 90684816`（报告+复盘+参数+天气映射）→ `c39ff64c`（红彩/军情/盘口时序/开赛时间）；master `76128866 → b9a021af`（fetch_weather 补 斯达/特尔斯达 → Velsen + CITY_ZH 费尔森，worktree 单文件 2 行）。ls-remote 核验，线上报告/复盘/索引/matlas 当日页全 200。
- 天气闭环：首跑 0/10 全 SSL handshake timeout → 连续重跑 3 次 5/10 → 9/10 → 补 Velsen 映射后 **10/10**（005 恶劣）。**SSL 超时直接重跑，别急着查映射。**
- 红彩：**10/10 全采到**，仅 004「斯达 ↔ 特尔斯达」别名差异（同一场，非错配，保留）；统计 10 项 10 场、伤停/分析均有内容（005 伤停 0+0）。步骤2.6 与 matlas 前各跑一次，两次复核均只此一例。
- 情报：intel **10/10 场 60 条**（每场 6 条，懂球帝）；阵容站点覆盖 6/10；赛马会简报正常（opencc 缺失仍降级）。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 0 队 0 条（lineupstoday 七联赛全 HTTPError）；盘口 +39 点（121 场、59 场 ≥2 点）；开赛时间当日 1（001 17:30）+ 次日 9 全覆盖；裁判 26 场无当日对阵命中；体彩 49 项覆盖当日 9 联赛（英冠/荷乙无）→ 报告 11 处「中国体育彩票」、0 处 7M。
- matlas：先 cp 12 份当日 json 到 data/（hongcai/weather/referee/intel/odds_ticks 等，避开 11:43 定时作业只同步一半）→ import **85 日 / 1155 场 / 赛果 1138**（今日回填 0）；restore dry-run **0 缺失**（无需 --apply）；build --strict（1859 文件、红线 0、槽位 16=已接线 14）；publish 产物 `f9c5b1e40f`，CF 部署成功。
- 当日 matlas extras 实测：intel 6、weather 有、referee 无（当日无命中）、odds_ticks 1 点（001）。

## 2026-12-07（12:00 常规流水线 + matlas 同步）— 全链跑通，5 场（意甲2/法乙1/西甲1/葡超1）
- 步骤0：`git fetch origin master` 后 `git show 2cbb898a:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/318（备份 `_hist_backup_2026-12-07`）、赛果 4133 条 0 新增 0 更新、ODDS 回填 0 新增/3950 更新；无陈旧 batch；master HEAD `2cbb898a`。
- 5 场：001 威尼斯vs萨索洛(1:1)、002 佛罗伦萨vs卡利亚里(2:1)、003 罗德兹vs兰斯(1:1)、004 塞维利亚vs马拉加(2:0)、005 阿尔维卡vs摩雷伦斯(1:1)；赔率 5/5、H2H≥3 场 0/5、排名 4/5 → 冷启动 B✗ 全场；**1 档：比分精选 5 场全入选，大胆档 0 场**（落 muted 说明）；串关 方向A（004主胜×002主胜 1.98/47.5%）+ 信心A 38.35/1.72% + 冷门A 36.88/1.97% + 冷门B 37.05/1.59%；红线 grep 0、0 处 7M、5 处「中国体育彩票」。
- 链路：5 关键词各 5/5（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准）；头条口径变更 5 场；DRIFT 仍 league_baselines（亚冠精英111%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-06（22 场）：方向 9/22=**41%**、单点 3/22=14%、双档 7/22=32%、半全 6/22=27%（双档 10/22=45%）、总进球 3/22=14%、λ偏差 **-0.38**。⚠️ `daily_diag --days 10`：方向 **63/139=45.3%**（<50%）、λ 连续偏负 → **已按规则提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。1X2 校准：客胜 +5.7pp、平局 -3.2pp。
- 4.6：77 天 pk 57.99→58.51 / bd 24.48→32.40（holdout 21.2→30.2），**旋钮有变**：`pk_lambda_caps[2]` 3.2→3.8、`pk_degen_down` 0.85→0.8 → 采纳，重跑报告（字符数 247616 不变，属当日 5 场未触边界）并入库。
- 发布 gh-pages `9f920d46 → 52c0e39e`（报告+复盘+参数+天气映射）→ `ab9ca518`（红彩/军情/盘口时序/开赛时间）；master `2cbb898a → fd89f705`（fetch_weather 补 罗德兹→Rodez + CITY_ZH，worktree 单文件 2 行）。ls-remote 核验，线上报告/复盘/索引/matlas 当日页全 200。
- 天气：首跑读到昨日（步骤3 前跑会读旧 _calc_result.json，**必须先跑步骤3**）→ 重跑 4/5（缺罗德兹）→ 补 Rodez 映射后 **5/5**（无恶劣场次）。
- 红彩：**5/5 全采到、队名全一致（无 matchId 错配）**，统计 10 项 5 场、伤停/分析均有内容（005 伤停 0+0）；步骤2.6 与 matlas 前各跑一次，两次均 OK。
- 情报：intel **5/5 场 30 条**（每场 6 条，懂球帝）；阵容站点覆盖 3/5；赛马会简报正常（opencc 缺失仍降级）。
- 其他：伤停 28 队（德甲14/荷甲14，今日无对应）；军情 1 场（002，662 字；lineupstoday 西甲/意甲 HTTPError）；盘口 +5 点（83 场、60 场 ≥2 点，当日 5 场各 3 点）；开赛时间当日 0 / 次日 5 全覆盖（均为凌晨）；裁判 30 场仅 003/005 命中当日；体彩 49 项覆盖 4 联赛（意甲/法乙/西甲/葡超）→ 报告 5 处「中国体育彩票」、0 处 7M。
- matlas：先 cp 15 份当日 json 到 data/ → import **88 日 / 1205 场 / 赛果 1193**（今日回填 0）；restore dry-run 1 格（12-01-007 odds_full）→ --apply 后复核 0；build --strict（1917 文件、红线 0、槽位 16=已接线 14）；publish gh-pages 产物 `46c0b25608`、main `972953457b`（定时任务导入快照），CF 部署成功。
- 当日 matlas extras 实测：intel 6、weather 5/5、referee 2/5（003/005）、mood 1 场（002）、hc_stats/hc_dish 5/5、odds_ticks 各 3 点。⚠️ 核验时键名是 `extras.mood`（非 moods）、红彩走 `hc_*` 前缀，别按 `hongcai`/`moods` 查而误判「未导入」。
- 坑：Bash 里用 `python - <<'EOF' ... EOF` 写内联脚本会挂住（无输出、进后台）→ 改写临时 .py 文件再跑；`git status --cached` 不存在（用 `git diff --cached --name-only`）。

## 2026-12-08（12:00 常规流水线 + matlas 同步）— 全链跑通，10 场（欧冠9/英冠1）
- 步骤0：先 `git fetch origin master` 再 `git show f2fb40e7:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/319（备份 `_hist_backup_2026-12-08`）、赛果 4138 条 0 新增 0 更新、ODDS 回填 0 新增/3955 更新；无陈旧 batch；master HEAD `f2fb40e7`。
- 10 场：001 比利亚雷vs萨巴赫、002 维京vs费耶诺德（1X2 由比分盘反推）、003 女王巡游vs狼队（英冠）、004 罗马vs里斯本、005 拜仁vs斯拉维亚、006 巴萨vs曼城、007 那不勒斯vs布鲁日、008 维拉vs巴黎圣曼、009 雅典AEKvs加拉塔萨、010 曼联vs莱红牛；赔率 10/10、H2H≥3 场 0/10、排名 0/10 → 冷启动 B✗ 全场 → **1 档：精选 6=001/003/004/007/008/009，大胆 4=002/005/006/010**；串关 4 组（方向 A 1.65/63.2%、方向 B 1.98/58.3%、信心 A 52.50、冷门 A 43.50）；红线 grep 0、3 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 10/10（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准）；market_w 0.95（欧冠）；头条口径变更 4 场（001→3:0、002/003/009→1:1）；DRIFT 仍 league_baselines（亚冠精英111%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-07（5 场）：方向 **5/5=100%**、单点 0/5、双档 1/5=20%、半全 4/5=80%（双档 80%）、总进球 0/5、λ偏差 **-1.58**；前日 4 组串关仅方向 A 全中。`daily_diag --days 10`：方向 **67/134=50.0%**（恰在阈值，未 <50%）、1X2 差均 ≤4pp、λ 正负交替（+1.58/+0.38/-1.08/+0.72）→ **不触发重拟合**。
- 4.6：77 天 pk 57.99→58.51 / bd 24.48→32.40（与 12-07 逐字相同，天数未增），**旋钮逐字未变**（仅 `_meta.tuned_at`）→ 保持现有参数；文件变更故重跑报告（270819 字符不变）并入库。
- 发布 gh-pages `d8823dda → 3148f62f`（报告+复盘+参数+红彩/情报/天气/裁判/体彩榜/赛果）；rebase 冲突 index.html/odds_data.json（云端 01:56 自动作业）取本地新值（5035050 vs 5001676、2863444 vs 2851007）；未跟踪 `odds_history/2026-11-30.json` 挡 rebase，先移 `/c/tmp/jinbet_untracked_bak/`。master `f2fb40e7 → b50e84c0`（fetch_weather 补 雅典AEK/奥林匹亚科斯/帕纳辛纳科斯→Athens + CITY_ZH 雅典，worktree 单文件）。ls-remote 核验，线上报告/复盘/索引/matlas 当日页全 200。
- 天气闭环：首跑 9/10（缺雅典AEK）→ 补 Athens 映射 + CITY_ZH 后 **10/10**（002/003/010 恶劣、005/008 需留意）。
- 红彩：**10/10 全采到、队名 10/10 全一致（无 matchId 错配）**；003 英冠统计/伤停/分析全 0 项（源覆盖空），其余统计 10 项且伤停/分析有内容。
- 情报：intel **10/10 场 60 条**（每场 6 条，懂球帝）；阵容站点覆盖 10/10；赛马会简报正常（opencc 缺失仍降级）。
- 其他：伤停 28 队（德甲14/荷甲14，今日无对应）；军情 **0 场 0 条**（lineupstoday 英冠 HTTPError、欧冠无覆盖）；盘口 +15 点（93 场、55 场 ≥2 点，当日多场仅 1 点）；开赛时间当日 5 / 次日 10 全覆盖（10 场全为次日凌晨）；裁判 27 场无当日对阵命中；体彩 49 项含**欧冠+英冠**（第五节两名源各 1 处，7M 0）。
- matlas：先 cp 12 份当日 json 到 data/ → import **89 日 / 1215 场 / 赛果 1198**（今日回填 0）；restore dry-run 1 格（12-01-007 odds_full）→ --apply 后复核 0；build --strict（1929 文件、红线 0、槽位 16=已接线 14）；publish 产物 `18fe9b0282`、main `e071803225`（定时任务导入快照），CF 部署成功（1930 文件上传）。
- 当日 matlas extras：intel 6、weather 10/10、referee 9/10（003 无）、hc_stats 9/10（003 空）、odds_ticks 各 1 点（001/003/005 为 0，需 ≥2 点才出曲线）、mood 0（源缺口）。
- 坑：`_restore_extras.py` 对**当日新增未入库**的 day json 会打印 `skip ... Expecting value` —— 这是 `git show HEAD:` 取不到该文件导致，**不是文件损坏**，别去重建/重导。



## 2026-12-10（12:00 常规流水线 + matlas 同步）— 全链跑通，10 场（欧罗巴 8 / 欧协联 2）
- 步骤0：先 `git fetch origin master` 再 `git show 432f4fdb:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/321（备份 `_hist_backup_2026-12-10`）、赛果 4158 条 0 新增 0 更新、ODDS 回填 0 新增/3975 更新；无陈旧 batch；master HEAD `432f4fdb`。
- 10 场：001 马赛vs塞尔塔、002 比亚韦vs水晶宫（1X2 由比分盘反推）、003 安德莱vs霍芬海姆、004 阿尔克马vs格风暴、005 弗赖堡vs帕纳辛纳（欧协联）、006 AC米兰vs桑德兰、007 里昂vs圣吉联合、008 勒沃库森vs贝西克塔、009 伯恩茅斯vs比尔森、010 圣图尔登vs阿贾克斯（欧协联）；赔率 10/10、H2H≥3 场 0/10、排名 0/10（7M 无欧罗巴/欧协联映射）→ 冷启动 B✗ 全场 → **1 档：精选 6=001/002/004/005/008/009，大胆 4=003/006/007/010**；串关 4 组（方向 A 1.64/56.0%、方向 B 1.89/53.3%、信心 A 43.88/1.49%、冷门 A 35.94/1.83%）；红线 grep 0、3 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 10/10（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准）；头条口径变更 4 场（001/005/006/007→1:1）；Platt n=2975；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-09（10 场）：方向 **1/10=10%**、单点 0/10、双档 3/10=30%、半全 0/10（双档 20%）、总进球 3/10、λ偏差 **+1.07**。⚠️ `daily_diag --days 10`：方向 **47/108=43.5%**（<50%）、平局 -7.3pp/客胜 +8.0pp → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：79 天 pk 58.16→58.67 / bd 24.56→32.28（holdout 20.38→29.04），**旋钮逐字未变**（仅 `_meta`）→ 保持现有参数；文件变更故重跑报告（280881→280725 字符）并入库。
- 发布 gh-pages `cee56038 → b5f7a7f9`（单提交含报告+复盘+参数+红彩/情报/天气/裁判/体彩榜/军情/盘口/开赛时间）；rebase 冲突 index.html(6)/odds_data.json(3)/odds_history/index.json(1) 取本地新值；未跟踪 `odds_history/2026-12-02.json` 挡变基，先移 `/c/tmp/jinbet_untracked_bak/`。master `432f4fdb → 6c1a12bb`（fetch_weather 补 比亚韦/安德莱/圣图尔登，worktree 单文件 4 行）。ls-remote 核验，线上报告/复盘/索引 200。
- 天气：首跑 7/10（缺比亚韦/安德莱/圣图尔登）→ 补 Bialystok/Brussels/Sint-Truiden + CITY_ZH 后 **10/10**（003/004/005/007/008/010 恶劣、001/002 需留意）。
- 红彩：**10/10 全采到、队名 10/10 与 matches_data 完全一致（无 matchId 错配）**；统计 10 项 8 场（005/010 空）、伤停/分析 8 场有内容。
- 情报：intel **10/10 场 60 条**（每场 6 条，懂球帝）；阵容站点覆盖 10/10；赛马会首跑 TimeoutExpired、重跑正常（opencc 缺失仍降级）。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 **0 队 0 条**（lineupstoday 欧战无覆盖）；盘口 +9 点（87 场、58 场 ≥2 点）；开赛时间当日 10 / 次日 10；裁判 26 场无当日对阵命中；体彩 49 项**含欧罗巴+欧协联**（第五节两卡均为体彩榜，7M 0）。
- matlas：先 cp 9 份当日 json 到 data/ → import **91 日 / 1235 场 / 赛果 1218**（今日回填 0）；restore dry-run 1 格（12-01-007 odds_full）→ --apply 后复核 0；build --strict（1957 文件、红线 0、槽位 16=已接线 14）；publish 产物 `c821af2cda`、main `826d26ee2f`（定时任务导入快照），CF 部署成功（4663 文件）。
- 当日 matlas extras：intel 10/10、weather 10/10、referee 8/10、hc_stats/hc_dish 8/10、odds_ticks 9/10（多为 2 点）、mood 0（源缺口）、injuries 9/10。
- 坑：bash 里 `tail -c` 读该记忆文件会按 GBK 显示乱码，属终端编码非文件损坏。

## 2026-12-11（12:00 常规流水线 + matlas 同步）— 全链跑通，8 场（澳超2/德乙1/德甲1/意甲1/法甲1/英冠1/西甲1）
- 步骤0：`git fetch origin master` 后 `git show aaec1ebd:update_odds_net.py`（3410 行 / `变更判定`=3）；`[DEDUP-ALIGN]` 235/322（备份 `_hist_backup_2026-12-11`）、赛果 4168 条 0 新增 0 更新、ODDS 回填 0 新增/3985 更新；无陈旧 batch；master HEAD `aaec1ebd`。
- 8 场：001 阿德莱德vs麦克阿瑟、002 珀斯vs墨尔本城、003 马格德堡vs纽伦堡、004 汉堡vs沙尔克04、005 乌迪内斯vs弗洛西诺、006 欧塞尔vs图卢兹、007 博尔顿vs雷克斯、008 埃尔切vs塞维利亚；赔率 8/8、H2H≥3 场 0/8、排名 0/8 → 冷启动 B✗ 全场 → **1 档：精选 6=002/003/004/006/007/008，大胆 2=001/005**；串关 3 表（方向 A 003主胜×008客胜 3.17/30.8%、信心 A 40.25/1.53%、冷门 A 40.25/1.53%）；红线 grep 0、8 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 8/8（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准，007 Kalman 仅 1 次）；market_w 澳超/英冠 0.78、德甲/意甲/法甲 0.95、西甲 0.87；头条口径变更 5 场（002/004/007/008→1:1、006→1:2）；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-10（10 场）：方向 **5/10=50%**、单点 1/10、双档 3/10=30%、半全 3/10（双档 40%）、总进球 1/10、λ偏差 **-0.25**、至少一项 70%。`daily_diag --days 10`：方向 **48/112=42.9%**（连续第 3 日在 50% 下方）、平局 -7.1pp / 客胜 +7.8pp、模型与纯市场同选 100% → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：80 天 pk 58.31→58.81 / bd 24.25→31.88（holdout 18.27→26.92），**旋钮逐字未变**（pk_lambda_caps[2.6,3.0,3.8]/pk_degen_down 0.8/bd_* 全同，仅 `_meta` 计数）→ 保持现有参数；文件变更故重跑报告（272248→272066 字符）并入库。
- 发布 gh-pages `70e434bf → eb135daa`（单提交 31 文件：报告+复盘+参数+红彩/情报/天气/裁判/体彩榜/军情/盘口/开赛时间，无 rebase 冲突）；master `aaec1ebd → c80bc2ec`（fetch_weather 补 马格德堡→Magdeburg + CITY_ZH，worktree 单文件 3 行）。ls-remote 核验，线上报告/复盘/索引/matlas 当日页全 200。
- 天气：首跑 7/8 缺马格德堡 → 补映射后 **8/8**，全部 grade=ok（003 pop 20%、002/005 风 15.8/16.0 km/h）。
- 红彩：**8/8 全采到**、统计 10 项 8 场全有、伤停/分析 8 场均有内容；步骤2.6 与 matlas 前各跑一次均 8/8。
- 情报：intel **8/8 场 48 条**（每场 6 条，懂球帝）；阵容站点覆盖 5/8；赛马会首跑 TimeoutExpired、重跑正常（opencc 缺失仍降级）。
- 其他：伤停 30 队（德甲16/荷甲14，今日无对应）；军情 **2 场 50 条**（lineupstoday 五联赛 HTTPError）；盘口 +37 点（121 场、56 场 ≥2 点）；开赛时间当日 2（001 16:40/002 18:45）+ 次日 6 全覆盖；裁判 25 场无当日对阵命中（matlas referee 3 场按队名模糊命中）；体彩 49 项含**澳超**（第五节体彩优先）。
- matlas：先 cp 13 份当日 json 到 data/ → import **92 日 / 1243 场 / 赛果 1228**（今日回填 0）；restore dry-run 1 格（12-01-007 odds_full）→ --apply 后复核 0；fetch_squads 26 联赛（部分 HTTP 567 但继续）、enrich_squads 正常；build --strict（1967 文件、红线 0、槽位 16=已接线 14）；publish 产物 `85681b3456`、CF 上传 1969 文件部署成功。
- 当日 matlas extras：intel 8/8、weather 8/8、injuries 8/8、odds_ticks 8/8（各 ≥2 点）、hc_stats/hc_dish 8/8、mood 2、referee 3。
- 坑：`_optimize_selection.py` 前 `cp selection_tuning.json /c/tmp/...` 若源不存在会静默产出空文件 → 判断旋钮变化要用 `git diff selection_tuning.json`（本日只有 `_meta` 变化）。

## 2026-12-13（12:00 常规流水线 + matlas 同步）— 全链跑通，20 场（英超4/意甲3/日职2/西甲2/法甲2/德甲2/日乙1/澳超1/荷甲1/葡超1/挪超1）
- 步骤0：`git fetch origin master` 后 `git show 6aaa95f3:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/324（备份 `_hist_backup_2026-12-13`）、赛果 4196 条 **1 新增** 0 更新、ODDS 回填 0 新增/4013 更新；无陈旧 batch；master HEAD `6aaa95f3` 全程未变。
- 20 场、赔率 20/20、H2H≥3 仅 1/20、排名 15/20 → **2 档**：精选 12=第1档 002/006/009/010/013/017 + 第2档 001/008/012/015/019/020；大胆 8=004/011/014/018 + 003/005/007/016；串关 6 组（方向 A 2.58/33.5%、方向 B 4.73/19.2%、信心 A 226.20、信心 B 540.31、冷门 A 364.00、冷门 B 586.62）；红线 grep 0、12 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 20/20（市场混合( / 比分矩阵对齐发布1X2 / Platt / Kalman / 动态校准）；Platt n=3029；HEDGE 模型 0.370/市场 0.630→当日权重 0.700；头条口径变更 13 场（比分盘覆盖 20/20）；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-12（20 场）：方向 **11/20=55%**、单点 2/20=10%、双档 4/20=20%、半全 9/20=45%（双档 65%）、总进球 7/20=35%、至少一项 55%、λ偏差 **+0.01**；前日 6 组串关仅方向 A 全中。`daily_diag --days 10`：方向 **51/122=41.8%**（长期 51.2%）、平局 -7.9pp / 主胜 +4.1pp、模型与市场同选 100% → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：82 天 pk 58.35→58.84 / bd 23.66→31.10，**旋钮逐字未变**（仅 `_meta` 计数与 obj 数值）→ 保持现有参数；文件变更故重跑报告（558444 字符不变）并入库。
- 发布 gh-pages `8a604be9 → eacfebfa`（单提交 24 文件：报告+复盘+参数+红彩/情报/天气/裁判/体彩榜/赛果/军情/开赛时间；含 update_odds_net.py 换成 master 正本 -173 行）；master 无脚本改动未推。ls-remote 核验，线上报告/复盘/索引首次 404 → 约 45s 后 200。
- 天气：首跑即 **20/20**（001/003 恶劣；002/005/007/009 需留意）。
- 红彩：**20/20 全采到、队名 20/20 与 matches_data 完全一致（无 matchId 错配）**；统计 10 项 20 场、伤停/分析 20 场均有内容。
- 情报：intel **20/20 场 120 条**（每场 6 条，懂球帝）；阵容站点覆盖 14/20；赛马会简报正常（opencc 缺失仍降级）。
- 其他：伤停 30 队（德甲16/荷甲14）；军情 2 场；开赛时间 51 场（当日 21/次日 7）；裁判 20 篇**无当日对阵命中**（referee 归档 0）；体彩 49 项含澳超+挪超。
- ⚠️ 数据源异常：法甲同列 010「里昂 vs 里尔」与 020「里昂 vs 马赛」两场均以里昂为主队（竞彩编号各自有效、赔率齐全），按「不得删除已有比赛」保留并在回复中标注。
- ⚠️ 本地 `_calc_engine.py` 有未提交的 7 行追加（snapshot 增 rq/big/upset 明细），非本轮产生 → 已备份 `_bak_local_edits_20261213/_calc_engine.diff`，未纳入 commit。
- 坑：`git add -u` 会连带暂存 `_calc_engine.py` 与 `.workbuddy/*`，改用**显式文件列表**暂存更安全。

## 2026-12-14（12:00 常规流水线）— 全链跑通，6 场（荷乙/意甲/法乙/英超/西甲/葡超各1）
- 步骤0：`git fetch origin master` 后 `git show 83065f2e:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/325（备份 `_hist_backup_2026-12-14`）、赛果 4216 条 20 新增 0 更新、ODDS 回填 0 新增/4033 更新；无陈旧 batch；master HEAD `83065f2e` 未变。
- 6 场、赔率 6/6、H2H≥3 0/6、排名 4/6 → 冷启动 B✗ 全场 → **1 档：精选 6 场、大胆档 0 场**；串关 4 组（方向 A 1.60/60.7%、方向 B 2.73/29.9%、信心 A 37.38、信心 B 49.50）；红线 grep 0、7 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 6/6 + HEDGE 6/6；头条口径变更 4 场（002/003/005/006）；DRIFT 仍 league_baselines（非今日联赛）。
- 复盘 12-13（20 场）：方向 **4/20=20%**、单点 1/20、双档 1/20、半全 1/20（双档 35%）、总进球 7/20、λ偏差 **-0.94**；前日 6 组串关全挂。`daily_diag --days 10`：方向 **53/138=38.4%**、平局 -6.0pp → **提示应触发离线重拟合**，未执行。
- 4.6：83 天 pk 57.65→58.49 / bd 21.87→30.12，**旋钮实变**（pk_lambda_caps[2] 3.8→3.0、pk_degen_down 0.8→0.9）→ 采纳并重跑报告。
- 发布 gh-pages `1217f44b → 66b8c049`（28 文件）；云端 3 个自动作业提交，冲突 index.html/odds_data.json/results_data.json 取本地新值；未跟踪 `odds_history/2026-12-05.json` 挡 rebase 先移 `/c/tmp/jinbet_untracked_bak/`；本地 `_calc_engine.py` 7 行与记忆文件先 stash 后 pop。线上首次 404、约 55s 后 200。
- 天气 6/6（004 warn）；红彩 6/6（001 荷乙源空）；intel 6/6 场 36 条；阵容 3/6；裁判 24 场无命中；体彩 49 项含荷乙/法乙。
- 坑：无 baseline 可 cp 时改用 `git diff selection_tuning.json` 判旋钮；006「布拉迪斯」即红彩「布拉加」（`update_odds_net.py:31` 映射），非错配。


## 2026-12-15（12:00 常规流水线）— 全链跑通，1 场（澳超：阿德莱德 vs 布里斯班）
- 步骤0：`git fetch origin master` 后 `git show ea436128:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/326（备份 `_hist_backup_2026-12-15`）、赛果 4216→4222（6 新增 0 更新）、ODDS 回填 0 新增/4039 更新；无陈旧 batch；master HEAD `ea436128` 未变。
- 1 场、赔率 1/1、H2H≥3 0/1、排名 0/1（7M 无澳超映射）→ 冷启动 → **1 档：精选 1=001，大胆档 0 场**；**串关 0 组**（当日可串场次不足）；红线 grep 0、2 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词全含（市场混合(78% / 比分矩阵对齐发布1X2 / Platt / Kalman / 动态校准）；λ 1.48/1.17 总分 2.64，1:1 15.7%，头条口径变更 0 场；market_w 0.78（澳超）；DRIFT 仍 league_baselines（非今日联赛）。
- 复盘 12-14（6 场）：方向 **2/6=33%**、单点 1/6=17%、双档 0/6=0%、半全 2/6=33%（双档 33%）、总进球 3/6=50%、λ偏差 **+0.37**。`daily_diag --days 10`：方向 **51/134=38.1%**（连续多日 <50%）、平局 -5.2pp → **提示应触发离线重拟合（market_calib / Platt）**，未执行。
- 4.6：84 天 pk 57.56→58.39 / bd 21.61→29.76，**旋钮逐字未变**（仅 `_meta`）→ 保持现有参数（沿用 12-14 已采纳值 pk_lambda_caps[2.6,3.0,3.0]/pk_degen_down 0.9）；文件有变故重跑报告（98072 字符不变）并入库。
- 天气：首跑读到 12-14 → 步骤3 后重跑 **1/1**。红彩 **1/1 采到、missing 0**，但 001 统计 0 项/伤停 0+0/分析 0+0（澳超源覆盖空）；情报 **1/1 场 6 条**（懂球帝）；阵容覆盖 0/1；裁判 21 场无命中；体彩 49 项（含澳超）。
- 发布 gh-pages `1e68586b → ab851878`（单提交）；rebase 冲突 index.html/odds_data.json/results_data.json/odds_history(3)/results_history(1) 取本地新值；本地 `_calc_engine.py` + 记忆文件 stash 后 pop。线上报告/复盘首次 404、约 45s 后 200。

## 2026-12-16（12:00 常规流水线）— 全链跑通，7 场（日职2/杯赛1/英联赛杯2/意大利杯1/荷兰杯1）
- 步骤0：`git fetch origin master` 后 `git show a97b0a4a:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/327（备份 `_hist_backup_2026-12-16`）、赛果 4222→4223（1 新增 0 更新）、ODDS 回填 0 新增/4040 更新；无陈旧 batch；master HEAD `a97b0a4a` 未变。
- 7 场：001 大阪钢巴vs柏太阳神、002 鹿岛鹿角vs町田泽维、003 巴黎圣曼vs马姆洛迪、004 水晶宫vs桑德兰、005 利物浦vs伯恩茅斯、006 那不勒斯vs佛罗伦萨、007 埃因霍温vs维迪斯；赔率 7/7（003/007 由比分盘反推）、H2H≥3 0/7、排名 0/7 → 冷启动 B✗ 全场 → **1 档：精选 6=001/002/003/004/006/007，大胆 1=005**；串关 4 组（方向 A 1.36/77.7%、方向 B 2.56/37.9%、信心 A 38.06、信心 B 39.00）；红线 grep 0、2 处「中国体育彩票」、手写 7M 旧榜 0（4 处 7M 仅来源说明/无榜提示）。
- 链路：5 关键词各 7/7（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准），HEDGE 6/7；头条口径变更 6 场（001/003/004/005/006/007）；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-15（1 场）：方向 **0/1=0%**、单点 0/1、双档 0/1、半全 0/1（双档 0%）、总进球 0/1、λ偏差 **+1.64**；前日无串关表。`daily_diag --days 10`：方向 **44/112=39.3%**（长期 51.2%，模型与市场同选 100%）、平局 -3.8pp → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：84 天 pk 57.56→58.39 / bd 21.61→29.76（与 12-15 逐字相同），**旋钮逐字未变**（仅 `_meta.tuned_at`）→ 保持现有参数；文件有变故重跑报告（179117 字节不变）并入库。
- 发布 gh-pages `5a08cad5 → 47548807`（单提交 28 文件）；rebase 冲突 index.html/odds_data.json/odds_history/2026-11-29.json 取本地新值；未跟踪 `odds_history/2026-12-08.json`、`results_history/2026-12-09.json` 挡变基，先移 `/c/tmp/jinbet_untracked_bak/`；本地 `_calc_engine.py`(7行)+记忆文件 stash 后 pop。约 45s 后线上报告/复盘/索引全 200。
- 天气 **7/7 首跑全覆盖**（004 恶劣，其余 ok）；伤停 30 队（德甲16/荷甲14）；军情 0 队；阵容覆盖 0/7；裁判 19 篇无当日对阵命中；盘口 +5 点（77 场、43 场 ≥2 点）；开赛时间当日 2 / 次日 5；体彩 49 项（含日职，第五节 2 处体彩、0 处手写 7M）。
- 红彩：**源站当日全部返回空 data**（compare/{id} 返回 `{}`，7 场统计 0 项/伤停 0/分析 0）；且 003 matchId 2043490 指向旧场次「埃及甲 哈马姆vs比亚拉SC 2021-06-06」→ 已从 matches 剔除并移入 missing（count=6）；报告红彩块无实质内容。
- 情报：intel **7/7 场 42 条**（每场 6 条，懂球帝）；赛马会简报正常（opencc 缺失仍降级）。

## 2026-12-17（11:32 常规流水线）— 全链跑通，8 场（欧协联 8）
- 步骤0：`git fetch origin master` 后 `git show 39ec5c5e:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/328（备份 `_hist_backup_2026-12-17`）、赛果 4223→4230（7 新增 0 更新）、ODDS 4127（回填 0 新增/4047 更新）；无陈旧 batch；master HEAD `39ec5c5e` → `a74e9fd6`（fetch_weather 补 贝红星→Belgrade、北西兰→Farum + CITY_ZH）。
- 8 场：001 贝红星vs特拉布宗、002 特温特vs阿拉木图、003 中日德兰vs斯海杜克、004 亚特兰大vs米亚尔比、005 北西兰vs库奥皮奥、006 摩纳哥vs红色小鬼、007 根特vs布兰、008 阿贾克斯vs赫塔费；赔率 8/8（4 场比分盘反推 1X2）；H2H≥3 0/8、近期 5/8、排名 0/8；冷启动 3 场（005/006/007）→ 非冷启动 5 → **1 档：精选 5=001/002/003/004/008，大胆档 0 场**；串关 6 表（方向 A 006×008 2串1 1.41/69.7%、方向 B 005×002 1.43/76.6%、信心 A 36.23、信心 B 37.38、冷门 A 37.38、冷门 B 43.12）。
- 链路：5 关键词各 8/8（市场混合(/比分矩阵对齐发布1X2/Platt/Kalman/动态校准）；Platt n=3062；头条口径变更 6 场（001/003/005/006/007/008）；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%）。
- 复盘 12-16（7 场）：方向 **5/7=71%**、单点 2/7=29%、双档 3/7=43%、半全 3/7=43%（双档 57%）、总进球 2/7=29%、至少一项 6/7=86%、λ偏差 **+0.38**；前日 4 组串关仅方向 A 全中。`daily_diag --days 10`：方向 **40/97=41.2%**（连续多日 <50%）、客胜 +3.5pp/平局 -2.4pp → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：85 天 pk 57.94→58.76 / bd 21.35→29.41（holdout 14.82→20.36），**旋钮逐字未变**（仅 `_meta` 计数）→ 保持现有参数；文件变更故重跑报告（195802 字符不变）并入库。
- 发布 gh-pages `538fec9e → 9a159a7c`（单提交 318 文件）；rebase 冲突 index.html/odds_data.json/results_data.json/odds_history/2026-11-27.json 取本地新值；本地 `_calc_engine.py`(7行)+记忆文件 stash 后 pop。线上报告/复盘首次 404（Pages 构建滞后）。
- 天气：步骤2.6 首跑读到 12-16 → 步骤3 后重跑 6/8，缺 贝红星/北西兰 → 补映射后 **8/8**（004/006 恶劣）。
- 红彩：**8/8 采到、missing 0、队名全一致**，但仅 001 有实质内容（统计 10 项/伤停/分析），其余 7 场源站空（欧协联覆盖空）。情报：**8/8 场 48 条**（每场 6 条，懂球帝）；阵容站点覆盖 8/8；裁判 20 篇无当日对阵命中；伤停 30 队（德甲16/荷甲14，无对应）；体彩 49 项含欧协联（报告 2 处「中国体育彩票」、0 处 7M）；红线 grep 0、0 处 7M。

## 2026-12-18（11:32 常规流水线）— 全链跑通，8 场（澳超/法国杯/德乙/意甲/荷乙/德甲/英冠/美职 各1）
- 步骤0：`git fetch origin master` 后 `git show d26d1010:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/329（备份 `_hist_backup_2026-12-18`）、赛果 4230→4238（8 新增 0 更新）、ODDS 4167（回填 0 新增/4055 更新）；无陈旧 batch；master HEAD `d26d1010` → `e71dc44c`（fetch_weather 补 4 城市映射）。
- 8 场：001 悉尼FCvs珀斯、002 尼斯vs图卢兹、003 纽伦堡vs奥斯纳、004 弗洛西诺vs拉齐奥、005 格拉夫vs赫拉克勒、006 拜仁vs不来梅、007 西布罗姆vs谢菲联、008 温哥华vs新英格兰；赔率 8/8、H2H≥3 0/8、排名 0/8（7M 无 法国杯/澳超/英冠/荷乙 映射）→ 冷启动 B✗ 全场 → **1 档：精选 6=001/002/003/005/007/008，大胆 2=004/006**；串关 6 组（方向 A 1.84/49.7%、方向 B 2.20/39.7%、信心 A 50.62、信心 B 42.25、冷门 A 48.75、冷门 B 43.88）；红线 grep 0、报告 0 处手写 7M 旧榜（仅来源说明 1 处）。
- 链路：5 关键词各 8/8 + HEDGE 8/8；头条口径变更 3 场（001→2:1、002/007→1:1）；DRIFT 仍 league_baselines（非今日）。
- 复盘 12-17（8 场）：方向 **6/8=75%**、单点 0/8、双档 2/8=25%、半全 5/8=62%（双档 62%）、总进球 1/8=12%、至少一项 7/8=88%、λ偏差 **-0.61**；前日 6 组串关仅方向 B 全中。`daily_diag --days 10`：方向 **41/100=41.0%**（连续多日 <50%）、平局 -3.2pp、模型与市场同选 100% → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：86 天 pk 58.01→58.83 / bd 21.10→29.07（holdout 14.82→18.39），**旋钮逐字未变**（仅 `_meta`）→ 保持现有参数；文件变更故重跑报告（228195 字符不变）并入库。
- 发布 gh-pages `af0549e5 → 3443cdcd`（单提交）；rebase 冲突 index.html/odds_data.json/results_data.json/odds_history(2)/results_history(1) 取本地新值；本地 `_calc_engine.py`(7行)+记忆文件 stash 后 pop。线上报告/复盘首查即 200。
- 天气：步骤2.6 首跑读到 12-17 → 步骤3 后重跑 4/8（缺 纽伦堡/格拉夫/西布罗姆/温哥华）→ 补映射后 **8/8**（001/002/004/007/008 恶劣）。
- 红彩：8/8 采到但 **007 matchId 错配**（指向希腊女超 2021-06-06 Ergotelis(w) vs Avantes Chalkidas(w)）→ 已剔除并移入 missing（count=7）；且 8 场源站统计/伤停/分析全 0 项。情报：**8/8 场 48 条**（每场 6 条，懂球帝）；阵容覆盖 3/8；裁判 17 场无当日对阵命中；伤停 30 队（德甲16/荷甲14，无对应）；体彩 49 项（报告 7 处「中国体育彩票」）。

## 2026-12-19（16:11 常规流水线）— 全链跑通，19 场（日职4/英超5/德甲3/意甲2/西甲2/澳超1/英冠1/荷甲1）
- 步骤0：`git fetch origin master` 后 `git show 95adb176:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/330（备份 `_hist_backup_2026-12-19`）、赛果 4238→4249（11 新增 0 更新）、ODDS 去重移除 2 条空赔率别名行；无陈旧 batch；master HEAD `95adb176` → `3f082e68`（fetch_weather 补 水户蜀葵→Mito / 墨尔本城→Melbourne + CITY_ZH）。
- 19 场、赔率 18/19、H2H≥3 1/19、排名 4/19（7M 9 队）→ 无冷启动 → **2 档**：精选 12、大胆 8；串关 6 表（方向 A 1.76/50.9%、方向 B 3.37/27.2%、信心 A 213.28、信心 B 234.90、冷门 A 268.82、冷门 B 367.20）；红线 grep 0、9 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 19/19（市场混合( / 比分矩阵对齐发布1X2 / Platt n=3089 / Kalman / 动态校准）；HEDGE 模型0.373/市场0.627→当日权重0.700；DRIFT 仍 league_baselines（亚冠精英108%/日联赛杯80%/德乙50%，非今日）。
- 复盘 12-18（8 场）：方向 **7/8=88%**、单点 1/8=12%、双档 2/8=25%、半全 5/8=62%（双档 88%）、总进球 1/8=12%、至少一项 7/8=88%、λ偏差 **-0.46**；前日 6 组串关 2 组全中（方向 A/B）。`daily_diag --days 10`：方向 **43/98=43.9%**（连续多日 <50%）、单点 7.1%、双档 21.4%、模型与市场同选 100% → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：87 天 pk 58.03→58.84 / bd 20.86→28.74（holdout 14.31→17.76），**旋钮逐字未变**（仅 `_meta`）→ 保持现有参数；文件变更故重跑报告并入库。
- 发布 gh-pages `83e192ee → 3b2d3e9b`（单提交 322 文件）；rebase 冲突 index.html/odds_data.json/results_data.json/odds_history/2026-12-10.json 取本地新值；本地 `_calc_engine.py`(7行)+两记忆文件 stash 后 pop。首次 404 → 约 45s 后线上报告/复盘 200。
- 天气：步骤2.6 首跑读到 12-18 → 步骤3 后重跑 17/19（缺水户蜀葵/墨尔本城）→ 补映射后 **19/19**（002/006/011/015/019 恶劣、008/014 需留意）。
- 红彩：19/19 采到但 **007/014 matchId 错配**（007→美超 马塔塔vs牙买加海洋俱乐部、014→巴地区 特雷泽vs纳塔尔）→ 已剔除并移入 missing（count=17）；仅 005 有实质内容（统计 10 项/伤停/分析/盘路），其余 16 场源站空。
- 情报：**19/19 场 114 条**（懂球帝，每场 6 条）；阵容覆盖 14/19；裁判 22 场无当日对阵命中；伤停 30 队（德甲16/荷甲14，无对应）；体彩 49 项含日职/英超等（报告 9 处「中国体育彩票」）。

## 2026-12-20（11:32 常规流水线）— 全链跑通，15 场（澳超1/荷甲1/意甲4/西甲2/法国杯1/英超3/德甲3）
- 步骤0：`git fetch origin master` 后 `git show 5cb778cd:update_odds_net.py`（3410 行 / 变更判定=3）；`[DEDUP-ALIGN]` 235/331（备份 `_hist_backup_2026-12-20`）、赛果 4249→4265（16 新增 0 更新）、ODDS 回填 0 新增/4082 更新；无陈旧 batch；master HEAD `5cb778cd` 未动（无脚本改动）。
- 15 场、赔率 14/15（001 阿德莱德vs纽喷气机缺赔率）、H2H≥3 0/15、排名 13/15（7M 26 队）→ 串关 4 组（方向 A 2.31/41.3%、方向 B 3.82/27.7%、信心 A 370.50、信心 B 425.25、冷门 A 253.58、冷门 B 263.25）；红线 grep 0、7 处「中国体育彩票」、仅 1 处 7M 来源说明。
- 链路：5 关键词各 15/15（市场混合( / 比分矩阵对齐发布1X2 / Platt n=3109 / Kalman / 动态校准）；头条口径变更 11 场；DRIFT 仍 league_baselines。
- 复盘 12-19（19 场）：方向 **9/19=47%**、单点 1/19=5%、双档 5/19=26%、半全 6/19=32%（双档 47%）、总进球 5/19=26%、至少一项 12/19=63%、λ偏差 **+0.60**。`daily_diag --days 10`：方向 **51/107=47.7%**（<50%）、单点 8.4%、双档 20.6%、模型与市场同选 100% → **已提示应触发离线重拟合（market_calib / Platt）**，未擅自执行。
- 4.6：88 天 pk 58.06→58.85 / bd 21.25（holdout 16.21），大胆档无候选达标 → 回退默认 `bd_total_shift=-1`（原 0），比分精选旋钮未变；文件变更已重跑报告并入库。
- 发布 gh-pages `2bf957c9 → d6a1e7ce`（rebase 3 个自动提交；冲突 index.html/odds_data.json/odds_history/2026-11-21.json 取本地新值；stash 本地 `_calc_engine.py` + 他组记忆后 pop）；ls-remote 一致，线上报告/复盘/索引约 45s 后 200。
- 天气：步骤2.6 首跑读到 12-19 → 步骤3 后重跑 **15/15**（008 恶劣，003/005/015 需留意）。
- 红彩：15/15 有返回但 **002/009 matchId 错配**（002→巴丁 复古体育vs姆里奇、009→巴地区 里奥布兰克PRvs艾斯波迪渥）→ 已剔除并移入 missing（count=13）；仅 001 有实质内容，其余 12 场源站空。
- 情报：**15/15 场 90 条**（懂球帝，每场 6 条）；阵容覆盖 13/15；裁判 22 场无当日对阵命中；伤停 29 队（德甲15/荷甲14，无对应）；体彩 49 项含当日联赛（报告 7 处「中国体育彩票」）。

## 2026-12-28（11:32 常规流水线）— 全链跑通，4 场（澳超1/葡超3）
- 步骤0：git fetch origin master 后 git show f0de0860:update_odds_net.py（3410 行 / 变更判定=3）；[DEDUP-ALIGN] 235/339（备份 _hist_backup_2026-12-28）、赛果 4305→4311（6 新增 0 更新）、ODDS 4204（回填 0 新增/4128 更新）；无陈旧 batch；master HEAD f0de0860 未变（无脚本改动，未动 master）。
- 4 场：001 悉尼FCvs麦克阿瑟、002 马里迪莫vs布拉迪斯、003 吉维森特vs阿罗卡、004 波尔图vs葡国民；赔率 4/4（1 场比分盘反推）；H2H≥3 0/4、排名 1/4、冷启动 0 场 → 1 档：精选 4=001/002/003/004，大胆档 0 场（场次偏少）；串关 2 组（方向 A 004主×002客 1.75/63.5%；信心 A=冷门 A 2串1 004 2-0×002 0-1 33.64/2.30% 同组合兜底）；红线 grep 0、3 处「中国体育彩票」、0 处 7M。
- 链路：5 关键词各 4/4（市场混合( / 比分矩阵对齐发布1X2 / Platt / Kalman / 动态校准）；market_w 0.78（澳超）；λ 001 1.90/1.37、002 1.05/2.01、003 1.36/0.95、004 2.69/0.34。
- 复盘 12-27（6 场）：方向 5/6=83%、单点 0/6、双档 0/6、半全 4/6=67%（双档 83%）、总进球 3/6=50%、λ偏差 +0.08；前日串关方向 B 全中。daily_diag --days 10：方向 51/89=57.3% 已回到 50% 以上、单点 6.7%、双档 24.7% → 无需触发离线重拟合。
- 4.6：91 天 pk 57.57→58.34 adopt=True（旋钮未变）/ bd 20.55→20.55 adopt=False → bd_total_shift 0→-1（回退默认）；文件变更已重跑报告（146923 字符不变）并入库。
- 发布 gh-pages 36d63dd9 → 12fa3c77（单提交）；rebase 冲突 index.html/odds_data.json/results_data.json 取本地新值；本地 _calc_engine.py+记忆文件 stash 后 pop。约 45s 后线上报告/复盘 200。
- 天气：步骤2.6 首跑读到 12-27 → 步骤3 后重跑 4/4；伤停 28 队（德甲14/荷甲14，无对应）；阵容覆盖 0/4；裁判 16 篇无当日对阵命中；开赛时间当日 3/次日 3；体彩 49 项。
- 红彩：3/4 采到，但 004 matchId 2043707 错配（指向「南港勇士后备队vs拉纳韦贝后备队」）→ 已剔除并移入 missing（count=3, missing 1）；001-003 统计 0 项/伤停 0/分析 0（源站空）。情报：4/4 场 24 条（每场 6 条，懂球帝）。
