# 第二编码者信度计分结果（v2.4.8 冻结样本）

计分日期：2026-12-11。输入：第二编码者返回的已完成工作簿（计分副本随本仓库发布于 `analysis/second_coder_scoring.xlsx`）；冻结样本：`audit/second_coder_sample.json`（40 对）、`audit/second_coder_claims.json`（60 条）；协议：`audit/SECOND_CODER_PROTOCOL.md`。两表行序、企业、Claim 编号、维度、标签与冻结样本逐行核对一致；全部判断值合法（任务1 Agree/Disagree 40/40，任务2 六类 60/60）。第二编码者未改动任何样本原文。

**结果概要：任务1（链接检查）一致率极低且方向系统性一致，任务2（类型再裁决）中等一致。这是真实的信度发现，不是计分错误；主编码结果不因分歧改动。**

## 任务1：链接检查（40 对）

- 原始一致率：**12/40 = 30.0%**
- Gwet's AC1（二分类）：**−0.346**（p_e=0.480；负值表示低于随机期望的一致）
- 冻结样本修正行处理（协议 Frozen-sample note）：第 2 行（Explorium × business_model, XB008）与第 10 行（Explorium × ai_position, XB003）按 v2.4.8 修正后 coverage_audit 计分——两单元现为 H 且无链接 claim，主编码立场记为 Disagree；第二编码者两行均判 Disagree，计为一致。未重抽样本。
- 敏感性：剔除这 2 个修正行后，38 对原始一致率 **10/38 = 26.3%**。
- **分歧 28 条，全部为同一方向：主编码 Agree（该 claim 支持该标签）、第二编码者 Disagree。** 第二编码者采用"claim 原文必须单独、字面陈述该属性"的严格读法；主编码的链接语义是"该 claim 为该标签提供证据支持（可结合案例上下文与其他 claim）"。两种口径不同，导致系统性分歧。少数分歧（如 BZ018 客户规模带与 smb 相反、AR009 run-rate 与 usage-based 无关、PS003  founding 信息与 human-supervised 无关、FH009 首日成交额与人类监督无关）即使在宽口径下也提示链接偏弱，值得逐条复核。

| 行 | 企业 | 维度 | 标签 | Claim | 冻结码 | 主编码 | 第二编码者 | 备注（第二编码者原文摘要） |
|---|---|---|---|---|---|---|---|---|
| 1 | Chatbase | pricing | subscription | CB014 | P | Agree | Disagree | 仅列五档价格金额，未写明固定周期 |
| 3 | Gradient | deliverable | completed-work | G004 | V | Agree | Disagree | 仅陈述 5 个工作日完成结账的时效承诺 |
| 4 | Polsia | deliverable | completed-work | PS007 | P | Agree | Disagree | 仅陈述 ARR 增长时间，未陈述交付物 |
| 5 | Light Anchor | human_relationship | human-supervised | LA012 | P | Agree | Disagree | "大部分自主"未直接陈述人类复核其余部分 |
| 6 | Bindwell | ai_position | back-office | BD008 | P | Agree | Disagree | 仅陈述扫描速度，未陈述内部工作定位 |
| 9 | Polsia | deliverable | completed-work | PS005 | P | Agree | Disagree | 内部执行闭环，未直接说明对客交付成果 |
| 13 | naive | economic_value_capture_mechanism | application-delivery | NV019 | H | Agree | Disagree | 推理成本节约作为留存机制，非应用产物交付 |
| 14 | Arena | ai_position | data-infrastructure | AR012 | P | Agree | Disagree | 平台规模数据，未直接陈述数据基础设施定位 |
| 15 | Enjamb Labs | customer_type | research-lab | E006 | P | Agree | Disagree | 原文为"130+ 生命科学公司"，非 research-lab |
| 16 | Bizmark | business_model | ai-native-service | BZ008 | P | Agree | Disagree | 仅说明 Otto 处理报价排期，未陈述构念全义 |
| 17 | Copperlane | business_model | ai-native-service | CP003 | P | Agree | Disagree | 仅陈述审阅提效 25 倍 |
| 18 | Gradient | economic_value_capture_mechanism | professional-augmentation | G012 | H | Agree | Disagree | 固定收费经济性，未提及增强构念要素 |
| 20 | Enjamb Labs | deliverable | data | E005 | P | Agree | Disagree | 集成目标系统功能，与数据交付无关 |
| 21 | Coconote | ai_position | front-office | C003 | P | Agree | Disagree | 创作者内容浏览量，与前台定位无关 |
| 22 | Coconote | deliverable | completed-work | C015 | H | Agree | Disagree | 价值层分析判断，非交付物陈述 |
| 24 | Bizmark | customer_type | smb | BZ018 | P | Agree | Disagree | 客户规模带 1000 万美元至数十亿，与 smb 相反 |
| 26 | Arena | pricing | usage-based | AR009 | P | Agree | Disagree | 年化营收跑率，与按量计费无关 |
| 27 | Jasper | business_model | ai-enabled-service | J004 | P | Agree | Disagree | ARR 数字，与服务模式构念无关 |
| 28 | Polsia | human_relationship | human-supervised | PS003 | P | Agree | Disagree | 成立时间与 0 员工，与人类监督无关 |
| 30 | Polsia | ai_position | end-to-end | PS004 | P | Agree | Disagree | 9 个 Agent 与 AI CEO，未直接陈述全流程覆盖 |
| 31 | mobvoi | economic_value_capture_mechanism | application-delivery | MV004 | V | Agree | Disagree | 毛利财务数据，与应用交付构念无关 |
| 34 | Copperlane | economic_value_capture_mechanism | workflow-automation | CP003 | P | Agree | Disagree | 提效 25 倍，未直接说明价值捕获机制 |
| 35 | Bizmark | ai_position | execution-layer | BZ009 | P | Agree | Disagree | 不替换 ERP、快速接入，未直接陈述执行层 |
| 36 | Light Anchor | customer_type | smb | LA005 | P | Agree | Disagree | 20,000+ 美国客户，未说明客户类型 |
| 37 | fathom-ai | human_relationship | human-supervised | FH009 | P | Agree | Disagree | 首日成交 $440K，与人类监督无关 |
| 38 | Gradient | ai_position | back-office | G005 | V | Agree | Disagree | 对账交易规模，未直接陈述后台定位 |
| 39 | mianbi-pineapi | business_model | ai-tooling | MP001 | P | Agree | Disagree | 产品名与买断价格，未陈述工具构念 |
| 40 | fathom-ai | business_model | subscription | FH013 | P | Agree | Disagree | 按月分红合伙关系，非订阅接入 |

## 任务2：证据类型再裁决（60 条）

- 原始一致率：**41/60 = 68.3%**
- Gwet's AC1（六类方案，双方实际使用全部 6 类，q=6）：**0.626**（p_e=0.155）
- 分歧 **19 条**。混淆矩阵（行=主编码，列=第二编码者；对角线为一致）：

| 主/二 | Verified | Company claim | Verified as reported | Third-party estimate | Hypothesis | Unconfirmed |
|---|---|---|---|---|---|---|
| Verified | 12 | 0 | 1 | 0 | 0 | 0 |
| Company claim | 2 | 10 | 2 | 0 | 0 | 5 |
| Verified as reported | 3 | 2 | 12 | 0 | 0 | 2 |
| Third-party estimate | 0 | 0 | 1 | 2 | 0 | 0 |
| Hypothesis | 1 | 0 | 0 | 0 | 5 | 0 |

- 分歧的三类可辨模式：
  1. **"Verified as reported" 与相邻类的边界**（约 10 条）：第二编码者把"多源证实存在冲突表述"升为 Verified（JU013/JU014/JU018/CP008），或把单一媒体转述降为 Company claim（FH008/BD006/C003）。主编码规则是"证实言说≠证实命题"，第二编码者部分接受了该规则但对"冲突本身即事实"另有读法。
  2. **内部笔记（provenance only）的处理**（5 条 Company claim→Unconfirmed：DL013/DL003/PS004/PS018/NV011＋CB007 VaR→Unconfirmed）：第二编码者认为无公开可回溯 URL 即 Unconfirmed；主编码按"公司曾如此表述"归 Company claim、内部笔记仅留 provenance。这是规则解释分歧，不是事实分歧。
  3. **单源产品/发布事实**（LA003、EL020、FA008、MP024）：公司页面/发布会报道的单源地位在两人间判定不同。
- EL020 的分歧值得注意：第二编码者指出工作簿中该 claim 的定价来源仅列单一媒体（WearableXP/Best In XR），按严格口径应为 Verified as reported——这与主编码"公司发布会产品事实"口径相抵，属可复核的具体质疑。

分歧逐条：

| 行 | 企业 | Claim | 主编码类型 | 第二编码者类型 | 备注（摘要） |
|---|---|---|---|---|---|
| 9 | june | JU013 | Company claim | Verified | 两独立来源证实盈利口径冲突存在 |
| 10 | light-anchor | LA003 | Company claim | Verified | YC 页面发布日期为可观察事实 |
| 12 | doola | DL013 | Company claim | Unconfirmed | （无备注；内部笔记来源） |
| 13 | june | JU018 | Verified as reported | Verified | Amplitude IR 披露证实曾作该表述 |
| 14 | june | JU014 | Verified as reported | Verified | 三独立来源证实团队人数记载冲突 |
| 15 | fathom-ai | FH008 | Verified as reported | Company claim | 单一 Fortune 访谈报道，缺第二独立来源 |
| 20 | chatbase | CB007 | Verified as reported | Unconfirmed | 两出处均 provenance only，不可回溯 |
| 23 | mobvoi | MV074 | Hypothesis | Verified | （无备注；市值换算被当作可核实计算） |
| 24 | copperlane | CP008 | Verified as reported | Verified | 三独立来源证实名单差异存在 |
| 28 | doola | DL003 | Company claim | Unconfirmed | 仅内部笔记，无公开来源 |
| 33 | fish-audio | FA008 | Company claim | Verified as reported | 官方博客＋二次报道均提及履历 |
| 34 | polsia | PS004 | Company claim | Unconfirmed | （无备注；内部笔记来源） |
| 35 | bindwell | BD006 | Verified as reported | Company claim | 单一 TechCrunch 创始人访谈自述 |
| 38 | polsia | PS018 | Company claim | Unconfirmed | 仅内部笔记，无公开可查来源 |
| 46 | mianbi-pineapi | MP024 | Third-party estimate | Verified as reported | 单一公众号转述官方行业框架 |
| 49 | coconote | C003 | Company claim | Verified as reported | 两媒体均转引 Quizlet 说法 |
| 53 | june | JU015 | Verified as reported | Unconfirmed | 核心是营收未披露、估算未采纳 |
| 56 | naive | NV011 | Company claim | Unconfirmed | 无 URL，仅内部笔记转述 |
| 60 | essilorluxottica-meta | EL020 | Verified | Verified as reported | 定价仅单一媒体报道，无第二独立来源 |

## 口径说明

- 任务1主编码立场：38 个常规样本对是主编码者建立的 claim→tag 链接，立场为 Agree（该 claim 为该标签提供证据支持）；2 个修正行按协议以修正后审计为准，立场为 Disagree。**第二编码者按工作簿指示的字面口径（"是否单独陈述该属性"）独立判断，未被告知主编码的宽口径语义；30% 的一致率度量的是两种口径下的可重复性，如实报告。**
- 原文口径：冻结样本 JSON 中 9 条 claim 原文为生成样本时的截断前缀（行 18、19、23、42、43、45、54、57、60），工作簿使用 register 完整原文；逐条核对工作簿原文均以冻结文本为前缀，内容一致，计分不受影响。
- AC1 公式：p_e = Σ π_k(1−π_k)/(q−1)，π_k 为两位编码者类别边际均值；AC1=(p_a−p_e)/(1−p_e)。任务1 q=2；任务2 q=6（双方实际使用全部六类）。
- 主编码结果不因分歧改动；分歧如实报告，供 §3.4 与修订说明使用。是否据分歧调整链接规则或个别单元，须由作者决定后另行执行。
- 复现：逐行明细见本仓库 `analysis/second_coder_scoring.xlsx`（含汇总、任务1明细 40 行、任务2明细 60 行）；完成的逐条评分已回填 `audit/second_coder_results_task1.csv` 与 `audit/second_coder_results_task2.csv`（行序与冻结样本一致）。计分经独立重算核验：逐行对齐、修正行口径、指标独立重算三项检查全部通过；本文件数值与计分工作簿逐项一致。