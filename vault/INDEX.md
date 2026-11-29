# Cycling Coach Vault — INDEX

> 这个文件**每个 session 自动加载**到 Claude Code / Gemini CLI 的 context。
> **保持 < 150 行**。详细内容放到下面引用的子笔记里，按需 Read 才加载。
> 路径: `/mnt/d/Cycling/vault/`  ｜ Owner: 吴佳乐 (wjlwjl1202@gmail.com)

---

## 这是什么

这是 ICU 自行车教练的**长期叙事记忆**。和 `icu/coach_memory/` 配合用：

- `icu/coach_memory/*.json` — 每次 sync 后**重新写入**的活体数值（FTP/CTL/ATL/PB/wellness）。**不要从 vault 读这些数字**，永远从 sync 输出读。
- `vault/` 这边 — **决策、事件、对话脉络**。这些不会被 sync 覆盖。

## 路由（写进哪里？）

| 内容类型 | 写到 |
|---|---|
| 这次教练会话的完整记录 | `sessions/YYYY-MM-DD-<slug>.md` 新建 |
| FTP / CP / 训练范式调整 | `decisions.md` append（带时间戳） |
| 比赛日历变更（新增/取消/优先级改） | `races.md` 替换对应段落 |
| KOM / 段目标（活跃 + 已完成） | `kom-targets.md`；当前Faber专页 `kom-targets-mount-faber.md` |
| 长期身体特质 / 装备 / 受伤史 | `athlete.md` 仅在事实变化时更新 |
| 临时 / sync 后即弃 | **不进 vault**，留在 `coach_memory/` |

## 子笔记

- [[coach-standard]] — **教练行为标准（2026-10-26，必读）**：调研出的顶级耐力教练做法＋本项目执行清单（先写依据再出课、偏好只改执行方式不改核心剂量、三选项＋分步格式、会话后自查）。
- [[nutrition/README]] — 独立营养日记入口（逐日摄入、计划与估算分开）；[[nutrition/foods]]为标签参考库。
- [[athlete]] — 长期定性特质（Type-II / 受伤史 / 装备 / 训练偏好）
- [[decisions]] — 教练决策日志（FTP 调整、范式转向、协议变更）
- [[races]] — 比赛日历 + 历史结果
- [[kom-targets]] — 历史林峰目标；当前Faber双向见 [[kom-targets-mount-faber]]
- [[training-plan]] — 2026-05 比赛块训练框架（历史参考，非当前计划）
- [[racemap]] — 5 月 4 场赛事详细情报（GPX 路线 + 阶段功率 + 战术 + 补给 + 难度评估）
- [[sites/mountain-3-climb]] — Mountain 3 单 climb 三段地形 (r1 陡 / r2 短陡+平路 / r3 长陡到顶)、stream 实测数据、训练适配建议（2026-05-12 锁定）
- [[sites/lck-training-loop]] — 当前新加坡持续训练场地；本人记录地形及连续性边界
- `sessions/` — 每次教练对话归档（按日期）
- `training-explainers/` — 外部训练科普（抖音等）的逐条核查与对本人的适用判定；`research/` 则是针对本人问题的证据核查

## 最近 5 次 session

- 2026-11-28 — [[sessions/2026-11-28-drcc-route-recheck]] — DRCC 路线复核：2026官方路线＝2025（怡保→Blue Valley约60km），旧"山顶平台＋3km缓上到1508m"作废。Strava：divider 3km 5.1%是第一次筛人；2025 Open A亚军30–36km掉队、冠军撑到约40km精英进攻后才落后（终点+1:02）；终点末0.6km约3.6%。坡度以Strava为准。
- 2026-11-06 — [[sessions/2026-11-06-rt-faber-kom-plan]] — RT FABER 的 Strava 2:48 是 crop 造成的，实际 2:58（侧路并入），已被 flagged。按真起点拿 2:48 单飞约需 480–530W（11/2 全力 435–443W），前 1 分钟有人领只省 15–20W；先恢复、DRCC 优先，短期目标是合规完整骑进前 10。11/07：侧路起点＋有人领，3 分钟全力约 480W 可稳拿、460W 是下限。
- 2026-11-06 — [[sessions/2026-11-06-week-review-heavy-legs]] — 10/27–11/2 七天 4 天接近全力＋连 3 晚短睡→11/4、11/6 同功率心率高、腿空（11/6 第 20–60min 约 195W 时 HR 149，10/21 是 138.5、10/28 是 128）。11/2 RT Faber 180s 441W，生涯 3 分钟最佳。11/7 休；11/8 不去 Crazies，改检查骑（A 室内 ERG195 75min）；11/9 休；11/10–12 看检查结果。
- 2026-11-01 — [[sessions/2026-11-01-faber-test-timing-and-pacing]] — 维持11/6早测Faber 633867，11/3–5只有氧；分段踩法：前600m 355–370W、陡段380–400W、0.9–1.2km守≥340、平段喘口气、末200m全给；雨天改室内3min，睡差/路湿顺延。
- 2026-10-30 — [[sessions/2026-10-30-clean-carbs-and-energy-guidance]] — 建议以自制正餐为主、每顿舒服满足、普通外食正常安排；“尽可能多吃”不作目标，碳水随训练恢复调，用数周趋势校准总量。不无限加食或固定控卡挨饿；已核UCI2025/2026原文，未改实际饮食。

## 当前活跃旗标

- **DRCC 最后两周课表（11/29，当前执行）**：[[plans/2026-11-29-drcc-final-two-weeks]]——12/1 Faber 多趟 300–320 W、12/6 Crazies 受控、12/7 起减量（赛周 4 次短骑）、12/11 出发前短骑、12/12 休；推算赛日 CTL 约 90、TSB 约 +7。比赛顺序模拟课本人已否决（平时不照搬比赛）；能力优先级与所需功率见[[sessions/2026-11-28-drcc-route-recheck]]。

- **牛肝与风险沟通（10/21最新计算覆盖机械频率建议）**：以[[sessions/2026-10-21-beef-liver-dose-calculation]]为准。澳洲AUSNUT生牛肝13600µg视黄醇/100g，150g/周配常见6–8蛋背景，按烹调保留75–80%约2600–2850µg/d、无损失约3300–3450，接近UL而非必然超量；批次/酸奶强化/完整周摄入未知。可100g/周或150g隔10–14天留余量，不再机械每月一次。500g冻重未解冻、疑冷冻不到−18，先测温分装，不建议一周赶吃。本人偏好少低风险警示，自述耐受不当更高维A上限证据；胡萝卜照常。

- **已答事实速查表（必读，勿再问）**：[[athlete-quick-facts]]——补给产品（三种胶与咖啡因规则、100PLUS 3L、户外不带面包）、作息（周四AWE夜骑、周日06:30出门）、健身器械、教练互动方式。

- **10/21补并入master的分支记录（之前其他会话看不到）**：DRCC赛道剖面与需求[[sessions/2026-10-19-drcc-route-and-demands]]；室内外LSD心率原始流复核[[sessions/2026-10-20-lsd-indoor-outdoor-hr-analysis]]；现状vs巅峰[[sessions/2026-10-17-peak-gap-and-recovery-status]]；Crazies领骑复核[[sessions/2026-10-18-crazies-threshold-lead-review]]；8×3 VO2复盘[[sessions/2026-10-20-eight-by-three-vo2-review]]。

- **10/23混合课已完成**：Faber六趟加权281W；LCK 296/303(12′)/306W（计划290/295/295×10′、加时加瓦二选一，实际两样都做，做功约+10%）；TSS203且TSB−25.4→10/24周六强制全休（碳水约5g/kg多放晚餐），周日Crazies正常角色（早上腿仍酸或HRV/静息心率明显变差则只跟车）；下次长课后段阈值3×12@300只加时；低踏频以10/23为上限参考（最陡段约50rpm，膝盖完全无感觉），先不往45以下压。复盘[[sessions/2026-10-23-faber-lck-mixed-ride-review]]；路线与补给计划见[[sessions/2026-10-23-faber-mandai-lck-mixed-route]]、[[plans/2026-10-23-faber-mixed-ride-fueling]]（revision28）。

- **10/20实际执行覆盖当日计划**：完成8×3min高强度，非30min持续校准；原校准不补课。本周主要质量为今天+周日Crazies、周四AWE按有氧意图；明日LSD根据实际恢复决定。本人有意快起步，第7/8趟RPE9/9.5，不据末组仍363W判有余量，也不单凭RPE判过量。若单堂主任务选VO2，可复现8×3约350–360W（先355），Faber备选5趟约4min从350W试行；近匀速先比较，快起步留选项，不声称已证效果优劣。6×4/8×4与营养细节见最新session。

- **CTL目标/负荷参考（10/25更新）**：ICU历史FTP已按本人定值改写81条骑行（5/8–6/9 315、6/10–30 305、7月270、8月分段260–290、9/25–10/4 285，其余300），10/25 CTL 78.7→81.3。CTL作参考区间：赛前减量开始约100、比赛日早上约95–100，不作硬目标、不挤掉减量；见[[decisions]] 2026-10-25。Riduck未改。

- **当前训练建议**：11/6 revision40 最新：11/2 已测 RT Faber（180s 441W），减量周先消化；11/8 不去 Crazies，改检查骑；11/10–12 看检查结果；633867 顺延。详[[sessions/2026-11-06-week-review-heavy-legs]]。以下为此前框架——以[[plans/2026-10-19-faber-and-drcc-eight-week]]最新revision（当前revision37＝10/27的[[plans/2026-10-27-lck-abc]]；revision36为10/26–11/1初步课表；revision35：DRCC 12/13短期A赛、已报名；每周硬课≤2、Crazies算1且终点后不加练、AWE纯有氧、其余Z2；建设周负荷约900（约15.5–16h），骑行时间自由；减量周11/6–11/12不一次砍太多、Faber测试11/6早）为准，只排未来约3天、滚动更新；菜单A/B/C仍见[[plans/2026-10-20-drcc-flexible-endurance-progression]]。 10/27当晚细化10/28–30见[[plans/2026-10-28-to-30-endurance-after-lck]]（revision38），含恢复分支。
- **课表库与大方向**：见plan「10/19补充①–④」；课型以补充③为准、表内格子仅参考，日期本人自调。
- **力量课（10/20本人已答，勿再问）**：可去健身房、膝无不适；无深蹲/硬拉条件，只有保加利亚蹲、倒蹬机、腿屈伸、腿弯举。每周1次，放有氧日之后、不放质量课前一天，赛前一周停；动作组次见plan「10/19补充」。
- **Faber与赛事边界**：双向映射时间不是官方PR，10/13反向端点存在匹配差异；Faber180s与生涯180s分开。DRCC主办海报列末档11/1，当前余位/资格、GPX待核，未报名；见最新session及races。

- **教练互动偏好（10/21更新）**：课表由教练直接定（日期/课型/瓦数/补给），写成分步结构并给每段理由，课型要有变化；只问体感/状态与已发生的数据疑点；不主动推ICU。已答过的事实（健身器械、100PLUS供应）勿再问。
- **10/18证据规则**：只引用近三年运动科学；10/19本人明确CP5只是无把握猜测、>1min未全力，不能计算损失；90d非上限；中高踏频已订正。Claude原稿在独立worktree，完整复核见最新session，未合并分支。

- **算法协作偏好**：复杂批量计算先给同项目Claude Code可执行prompt，教练复核整合；Claude已完成Cycling-lth，教练已验收；后续进度仍由bd跟踪，数据结果见最新session。

- **2026-10-16最新补充**：核心巅峰4/1–6/1、最后巅峰延至6/9且该日全力CP5必须补回；7月低量、8月复训；Crazies为主动筛选角色，计入强度。室内外同功率计，室内散热/补给与10/13主动停止原因已记；未来FTP无已证实保底数值，详见最新session。

- **2026-10-16更新**：以本次power-review session为准；目标2027 Nationals，常态10–15h，身体良好。9h示例已被新信息修正；出生/国籍/执照见athlete，勿反复问。

- **2026-10-16 当前入口**：长期目标为2027备赛；短期新增12/13 DRCC（10/17）；不喜欢天天训练。（"每周最多两次3.5h以上"已于10/25本人作废，骑行时间自由）5月比赛块的日程/状态旗标已归档至 [[archive/2026-05-race-block-flags]]，不能作为当前课表或生理结论。

> 任何"未完结"或"需要关注"的事，写在这里，解决后划掉。

## 长期规则（2026-05 锁定，仍有效）

> 下面是 5 月形成、仍适用的工作规则（原文保留）。当日状态与比赛周日程见 [[archive/2026-05-race-block-flags]]。

- 🔴 **HARD RULE 课表 single source of truth = ICU push workout_doc** (5/12 锁定)：vault 简写 ("3×3×450W") 仅做参考，引用必查 ICU push 的 workout_doc 真实 steps（之前混淆 race-rhythm = 3×3min 稳态 450W vs 真实 3 set × 6min 含 9 次 W' burst）
- 🔴 **HARD RULE 阀门设计降级 (5/12 锁定)**: HRV 单日数值不再硬挂 reps 上限（5/10 OU 与 5/12 30/30 用户两次覆盖阀门均 A 级完成，3 次决策阀门错 2 次）；reps 数由用户体感决定；阀门仅作"异常趋势信号"——HRV 连续 2-3 天下滑 **AND** RHR 比 baseline 高 5+ bpm 持续 2 天 → 教练主动 flag，但不指定 dose
- 🔴 **HARD RULE 累积（持续增长）**：
  - ~~单日 >200 TSS AND TSB <-20 → 次日强制休~~ **10/28本人作废**：停不停训由本人体感决定，TSS/TSB只作信息，教练不据此强制休，见[[decisions]] 2026-10-28
  - race-specificity 矩阵审计
  - W'/CP 物理核算（双层池 22+12=36）
  - 路骑优先
  - 周末避 Mountain 1（Mountain 2/3 OK）
  - 室内 ≤ threshold
  - 25km commute → workout_text 不写 commute out（ICU phantom 60min 顶）；30km → 写 10min
  - 场地清单：Mountain 1/2/3 + 本地平路
  - **Carb 自适应**: rest 5g/kg / 中训练 6-7 / 硬日 8-9 / race-day 8-10（不强求日常 7-8g/kg）
  - **Commute 功率不严格监控**: AP 150-180W 自然踩, race day eve < 150W 例外
- 🔴 **HARD RULE TSS 分级**：高 900+ / 普通 600-800 / 减量 400-600 / 大单日 200-300 — 见 [[athlete]] § TSS 负荷分级
- 🔴 **HARD RULE 课型 dose 评估标准 (5/10 锁定)**：OU/VO2max/W' burner/race-rhythm/SST 各有期望签名，不能跨用——OU "心率不到 Z5 + W' 不烧空" 是设计内的正常签名不是 bug
- 🔴 **HARD RULE HRV 闸门覆盖**：每月 ≤2 次主观覆盖，每次事后复盘；连续 2 周覆盖 → 闸门作为过载预警失效
- 🔴 **HARD RULE 课表里不出现 Z1 / <1h Z2** (5/11 锁定)：active recovery 选项 = 全休 或 ≥60min Z2，没有中间档；coach 不要安排 30-40min Z1 easy
- 🔴 **HARD RULE race-1 不开腿** (5/11 锁定)：赛前一天习惯休息或随便骑（commute），不要正式开腿课；race day morning warmup 自带激活
- 🔴 **HARD RULE race calendar 整体优先于单点 peaking** (5/11 锁定)：多场 race 块设计 plan 必须纳入整个 race block 的 adaptation 窗口（如 5/17→5/31 20 天 race block），不要只盯下一场 A 赛牺牲后续准备
- 🔴 **HARD RULE coach session 数据完整性自检** (5/12 锁定)：用户当日多次 ride 场景下 sync_data.py 默认抓取条数不够；coach session 开场必须 cross-check `ls icu_data_warehouse/5_Activities_Detail/ | grep <today>` 确认活动数量后再分析，否则会基于不完整 evidence 给出反向判定 — 比 sycophancy 更危险因为无 push-back 信号
- 🔴🔴 **HARD RULE rep 分析必须 invoke `stream-onset-detect` skill** (5/12 锁定 / 5/15 升级 R20)：Garmin 记圈 vs 真实摇车起爆有 1-3s 漂移。任何 rep/set/interval/lap/spike/race-rhythm 分析**第一步必须 invoke `stream-onset-detect` skill via Skill tool**, 不接受用 ICU lap `average_watts` 直接判定。**违反 case 2026-05-15**: 用 lap 数字判 5/15 race-rhythm "spike 5/9 达标 / 稳态刚卡 target", 重做 stream-detect 后:稳态 lap 318W→真实 338W (+20W over target), spike peak lap-avg 474W→真实 peak 579W (+99W over), 9/9 全部超 480W → 完成度从"中等达标"翻转为"明显 over-target"。**lap 系统性低估**: 稳态切前缘 ramp-up (12-17s) → 偏低 6%；spike 把恢复 tail 算进去 → 偏低 20%+。**完成度判定 (A/A+/B) 必须基于 stream-detected, 不是 lap**。例外: LSD/比赛/通勤短骑不需要。SessionStart hook 自动加载 R20 提醒 — 见 memory `feedback_lap_alignment_drift.md` + `feedback_coach_session_protocol_v2.md` R20 + skill `stream-onset-detect`
- 🔴 **HARD RULE 教练分析后必须主动互动** (5/12 锁定)：每次训练分析输出后必须主动抛 1-3 个具体问题问体感/疑点/与数据不符之处，不能单方向输出结论自以为是 — 见 memory `feedback_active_interaction.md`
- 🔴 **HARD RULE**: 功率曲线只有 ≤ 20min 是 at-max；55min 是 RPE 体感，**不可数学反推**；30+ min 全部 sub-max — 见 [[athlete]] §功率曲线数据质量
- 🔴 **HARD RULE**: 用乐观估计给用户台阶下 = sycophancy 变种 — 见 [[athlete]] § 反 sycophancy 个案

## sync 失败警告（持续）

- ✅ **2026-10-16 已修源码**（branch `claude/cycling-ai-assist-review-187e79`）：`PROXY_PORT` 不可达时自动直连；功率/心率曲线改用 `curves=90d/all` 并校验响应 id；空日历也覆盖 `events.json`；`training_analysis.json` 疲劳段改标 `last_ride_*`（当前 CTL/ATL/TSB 看 `fitness_trend.json` 的 current）；`plan_adherence.json` 不再评估 7 天前结束的旧计划（无近期计划时写 `status: no_recent_plan`）。

- 🟡 streams 为 list 的旧详情文件：`trend_analyzer.py` 已兼容（2026-10-16）；`refresh_physiology.py` 一侧（`icu_loader.normalize_streams`）有另一会话的未提交改动在处理，待其落地后再划掉。
