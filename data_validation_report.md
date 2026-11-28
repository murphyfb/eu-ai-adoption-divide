# Eurostat 数据验证报告：EU 企业 AI 采用规模差距

**阶段：** Dataset Acquisition and Validation（截至 2026-11-28；UTC 下载时间见 metadata）  
**研究问题：** *From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?*  
**范围修订：** Eurostat ICT 企业调查的目标总体为 10 人及以上企业；因此本报告中的 “small” 是 **10–49 人**，不代表 0–9 人微型企业。官方原始数据规模维度代码为 `size_emp`，并非方案预期的 `sizeclas`。

## 1. Executive Summary

Eurostat 官方 API 下载成功。原始 JSON-stat 响应和维度 metadata 已保存；Pandas 将全量响应展开为 435,456 个维度组合（7 个分类维度、数值、状态，共 9 列）。数据中的年份为 2021、2023、2024、2025，缺少 2022；没有插值。

按核心指标 `E_AI_TANY`、单位 `PC_ENT`、全活动范围 `C10-S951_X_K` 和 EU27 成员国筛选后，得到 324 行：27 国 × 4 波次 × 3 个规模组。324 个组合都有数值，复合分析键无重复。7 个数值带 `b`（时间序列中断）标记，集中在法国/瑞典 2023 年三个规模组、荷兰 2025 年小企业组。

作为描述性验证，EU27 聚合数值显示：大型与小型企业采用率差从 2021 年的 **22.29 个百分点**变为 2025 年的 **38.03 个百分点**；同期 10–49 人组从 6.12% 到 17.00%，250 人及以上组从 28.41% 到 55.03%。这是已发布比例的差值，不是因果结论；问卷波次和 `b` 标记需在最终叙事中披露。四张拟议图表都能基于实际数据生成，并应保留特殊标记提示。

**评分标准 PDF 后续在工作区确认。** 先前报告撰写时该文件未列出；第三阶段重新检查后发现 `Assignment 3 Part 2_ Final portfolio.pdf` 已存在，并按 PDF 抽取 30 项检查。详见 `rubric_checklist.md`。此前文件清单中关于 PDF 缺失/待提供的文字是过期状态。

## 2. Data Acquisition Method

- 官方 API：<https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ai?lang=en&format=JSON>
- 数据产品页面：<https://ec.europa.eu/eurostat/web/products-datasets/-/isoc_eb_ai>
- API 返回 JSON-stat 2.0；原始响应逐字节保存，不被清洗结果覆盖。
- 获取时间：`data/raw/eurostat_metadata.json` 中记录 UTC 时间戳、HTTP 状态、请求 URL、数据更新时间和原始文件 SHA-256。
- 重复运行：`python scripts/validate_eurostat.py`。需要 Python、Pandas、Requests：`python -m pip install pandas requests`。
- API 免费开放、无需 API key。Eurostat API 文档说明该 Statistics API 提供 JSON-stat 数据，官方数据库在有更新时每天两次同步；统计数据没有历史版本，因此本地原始快照是复现所必需的。[Eurostat API 说明](https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction)、[Statistics API 格式说明](https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-detailed-guidelines/api-statistics)。

## 3. Original Dataset Information

|项目|核验结果|
|---|---|
|Dataset name|Artificial intelligence by size class of enterprise (`isoc_eb_ai`)|
|发布方|Eurostat / European Commission|
|原始 URL|见上方 API URL；数据产品 DOI 为 `10.2908/isoc_eb_ai`|
|原始文件|`data/raw/eurostat_isoc_eb_ai.json`（1,064,729 bytes）|
|Metadata|`data/raw/eurostat_metadata.json`（含分类字段 label 和 code/label mapping）|
|处理数据|`data/processed/eurostat_ai_adoption.csv`（仅 EU27 核心范围）|
|复算统计|`data/processed/validation_summary.json`、`eu27_aggregate_trend.csv`、`country_size_gap.csv`|
|数据更新时间|API 报告 `2026-06-15T11:00:00+0200`；本次快照下载日期 2026-11-28（UTC 时间见 metadata）|
|格式/机器读取|JSON-stat 2.0；Python `requests` + Pandas；无 API Key|
|许可|Eurostat [Copyright notice and free re-use](https://ec.europa.eu/eurostat/help/copyright-notice) 说明 Commission reuse policy。需署名 Eurostat、列 DOI 和访问日期。该数据页未返回单独 SPDX/CC 许可证标识；数据集专属 license 字段记为 **NEEDS VERIFICATION**，提交时按其最新 reuse notice 引用。|
|Latest observation|2025（筛选后的 EU27 各国与 EU27 aggregate）|

## 4. Dataset Structure

### 原始数据响应与展开

JSON-stat 返回 7 个维度：`freq`, `size_emp`, `nace_r2`, `indic_is`, `unit`, `geo`, `time`。Pandas 按这些维度展开，并附 `value` 与 `status`，共 **435,456 行 × 9 列**。这是包括结构性空组合在内的全维度笛卡尔展开表，并非 435,456 个实际发布值。

|字段|实际含义|类型/示例|
|---|---|---|
|`freq`|时间频率|string；`A` 年度|
|`size_emp`|企业人数规模分类|string；`10-49`, `50-249`, `GE250`|
|`nace_r2`|NACE Rev.2 活动范围|string；本研究筛 `C10-S951_X_K`|
|`indic_is`|信息社会指标|string；核心 `E_AI_TANY`|
|`unit`|单位代码|string；核心 `PC_ENT`|
|`geo`|国家/地理实体|string；如 `FR`, `EU27_2020`|
|`time`|年份（API 的真实字段名）|string；`2021` 等|
|`value`|发布值|数值型 float；百分比|
|`status`|观测值状态标记|string/空；如 `b`, `|C`, `u`, `d`|

方案中的 `TIME_PERIOD`、`sizeclas` 不存在；真实字段分别是小写 `time`、`size_emp`。目标筛选表重命名 `time` 为 `year` 并增加国家、指标、单位、企业规模的可读 label；处理后 CSV 实际为 **324 行 × 13 列**（字段数按真实表头核对，修正此前 14 列误记）。

## 5. Field Definitions

以下维度说明和分类标签直接来自本次 API JSON-stat 的 `dimension` 元数据，完整列表保存在 `eurostat_metadata.json`。

|Dimension|官方 label / 在本研究的解释|
|---|---|
|`freq`|Time frequency；`A` = Annual|
|`size_emp`|Size classes in number of persons employed|
|`nace_r2`|NACE Rev.2 economic activity classification；`C10-S951_X_K` = 全部活动，排除农业/林业/渔业、采矿采石及金融保险活动（以官方 label 为准）|
|`indic_is`|Information society indicator；用 `E_AI_TANY`|
|`unit`|Unit of measure；用 `PC_ENT` = Percentage of enterprises|
|`geo`|Geopolitical entity (reporting)；EU27 成员国用两位国家代码|
|`time`|Time；年度调查波次|
|`value`|各维度交叉单元的统计值，百分比范围 0–100|
|`status`|由 JSON-stat observation status attribute 展开；空白表示未附状态标记，不代表缺失值|

## 6. Time Coverage

全数据集的有效年份为 **2021、2023、2024、2025**。用户指定的四个年份都存在，2022 不存在。调查波次不连续；所有变化比较只使用上述实际波次，不插值。当前 API 最新年份为 2025。

## 7. Country Coverage

API 维度共含 **36 个 `geo` 代码**（国家、地区/聚合实体混合）。核心研究切片只选 27 个 EU 成员国，不把 EU aggregate 当作国家观察值。每个年份、每个企业规模组均有 27 个有效国家观测，覆盖完全一致；324/324 个目标组合有值。

## 8. Enterprise Size Categories

API 提供的真实 `size_emp` 代码包括：

|代码|官方标签|本研究用途|
|---|---|---|
|`0_1`|From 0 to 1 person employed|不纳入；调查总体口径不支持把微型企业当作本分析总体|
|`0-9`|From 0 to 9 persons employed|不纳入核心比较|
|`2-9`|From 2 to 9 persons employed|不纳入核心比较|
|`10-49`|From 10 to 49 persons employed|Small（较小企业）|
|`50-249`|From 50 to 249 persons employed|Medium|
|`GE250`|250 persons employed or more|Large|
|`10-249`|From 10 to 249 persons employed|官方汇总组，不与 10–49/50–249 同时重复进入规模比较|
|`GE10`|10 persons employed or more|官方汇总组，不与分组数据重复进入比较|

目标调查总体覆盖 10 人及以上企业（及自雇者，详见调查方法）；因此题目中的 “small enterprises” 必须解释为 **10–49 人**。小于 10 人企业未被本研究核心样本覆盖。Eurostat 调查总体和行业边界见[ICT usage in enterprises metadata](https://ec.europa.eu/eurostat/cache/metadata/en/isoc_e_esms.htm)。分类年份间 API 代码保持上述结构；不将 `GE10`/`10-249` 当成独立互斥组。

## 9. AI Indicator Definitions

- **核心指标代码：** `E_AI_TANY`。
- **官方定义：** Enterprises using at least one of the AI technologies: text mining, speech recognition, natural language generation/speech synthesis, image recognition, machine learning, AI-based robotic process automation, autonomous robots/vehicles/drones，或生成图片/视频/声音的 AI 技术。
- **核心单位：** `PC_ENT` = Percentage of enterprises。每个国家/年/规模的值是企业比例，不是企业数。
- `E_AI_TANY` 本身在其他 unit 代码下可能对应不同分母；本分析固定 `PC_ENT`，避免比例分母变化。
- 2021、2023、2024、2025 API 元数据的指标代码与标签一致。该一致性说明代码/名称相同，不足以单独证明问卷题项和估计方法完全可比；法国、瑞典 2023 和荷兰 2025 的 `b` 标记正提示时间序列断点，需要结合方法元数据谨慎比较。

## 10. Missing Values and Data Quality

|检查项|结果|
|---|---|
|全维度展开表空 `value`|364,700 / 435,456 = **83.75%**；全表含不适用维度组合、未发布单元等结构性空值，不能作为目标分析缺失率解释|
|核心 EU27 切片空值|0 / 324（0%）|
|核心切片状态标记|317 无状态标记；7 个 `b` 时间序列中断|
|核心切片重复维度键|0；以 `geo + year + size_emp` 唯一|
|全维度键重复|0；以七个维度代码组合唯一|
|特殊标记（全展开表）|`u`: 1,062；`b`: 861；`|C`: 682；`d`: 29；`bu`: 27。全量状态频数详见 `validation_summary.json`|

Eurostat 元数据解释：`u` low reliability、`b` break in time series、`d` definition differs、`|C` confidential；`bu` 是多个状态组合。空值必须继续区分：核心切片没有空值；全维度展开的 null 可能来自结构组合/未提供数据，不能改成 0。报告没有把保密标记值替换成 0，也没有将空白 status 当作空值。Eurostat 通用标记说明见[官方符号和缩写说明](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Tutorial%3ASymbols_and_abbreviations)。

## 11. Preliminary Statistical Analysis

### EU27 aggregate：企业 AI 采用率及大型–小型差距

|调查年|Small 10–49 (%)|Medium 50–249 (%)|Large 250+ (%)|Large − Small（百分点）|小组相对 2021 变化（百分点）|大组相对 2021 变化（百分点）|差距相对 2021 变化（百分点）|
|---:|---:|---:|---:|---:|---:|---:|---:|
|2021|6.12|12.55|28.41|22.29|0.00|0.00|0.00|
|2023|6.41|13.07|30.48|24.07|0.29|2.07|1.78|
|2024|11.21|20.97|41.17|29.96|5.09|12.76|7.67|
|2025|17.00|30.36|55.03|38.03|10.88|26.62|15.74|

Large–Small adoption gap = **大型企业采用率 − 小型企业采用率**，单位是百分点。2021–2025 EU aggregate gap 增加 15.74 个百分点，说明这组描述性统计显示差距持续扩大；它不说明差距为何变化，也不是百分比增长率。

### 国家层级覆盖与差距排名

- 每一波次规模组均有 27 个 EU 国家值（每个规模×年 27/27）。
- 2025 年差距最大：斯洛文尼亚 **53.45 pp**；其次比利时 47.59 pp、芬兰 45.89 pp。
- 2025 年差距最小：罗马尼亚 **16.62 pp**；其次保加利亚 19.01 pp、克罗地亚 26.80 pp。
- 国家中位差距从 2021 年 **21.63 pp** 到 2025 年 **37.32 pp**；27 国中位数是国家间分布统计，不是加权 EU27 aggregate。
- 2021–2025 年差距变动并非每国都扩大：斯洛文尼亚增幅最大（+26.44 pp），丹麦差距缩小最多（−9.41 pp）。完整各国/波次数值见 `country_size_gap.csv`。

## 12. Chart Feasibility Assessment

|图表|字段与方法|有效数据量/缺失|可比性注意|判断|
|---|---|---|---|---|
|Enterprise Size Comparison|`geo`, `year`, `size_emp`, `value`; 按国家比较 `10-49`,`50-249`,`GE250`；百分比并列点/条图|每年 27×3=81 个值；缺失 0；2023 有法国/瑞典 6 个 `b` 标记，2025 荷兰小组 1 个 `b`|标明小企业为 10–49；状态标记通过注释/符号显示|可用于最终应用|
|Adoption Gap|同一国家同年 pivot；`GE250 - 10-49`，单位百分点|每年 27 个差值；缺失 0；gap 文件保留 `small_status`,`medium_status`,`large_status`,`has_break`；3 个国家-波次有 break|差值必须是 pp；不能把两个规模组换成不一致调查口径|可用于最终应用，需提示标记|
|Adoption Trend|`year`,`geo`,`size_emp`,`value`; 按实际波次画 EU aggregate 或国家线；只比较 2021/23/24/25|EU aggregate 每波次 3 组；国别趋势每组 27×4=108 值，缺失 0|波次间隔不等，横轴使用真实年份；不要把百分点变化误说成同比增长|可用于最终应用|
|Country Heatmap|`geo`,`year`,`size_emp=10-49`,`value`; 国家×调查年|27×4=108 个值，缺失 0；3 格带 `b`（法国/瑞典 2023、荷兰 2025）|色阶固定，缺失值和断点各有独立样式/注释|可用于最终应用|

四图均由当前有效数据生成无须补值。所有图需有可见数据标签或紧邻表格明细，使读者无需鼠标悬停也能读数；`b` 需以标记/图注展示。

## 13. Data Dictionary

### Dataset-level dictionary

|项目|说明|
|---|---|
|Dataset name|Eurostat `isoc_eb_ai`, Artificial intelligence by size class of enterprise|
|Original source / source URL|Eurostat；<https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ai?lang=en&format=JSON>|
|Licence|Eurostat 免费再利用政策页面适用；具体 SPDX license **NEEDS VERIFICATION**；引用 Eurostat DOI `10.2908/isoc_eb_ai`、下载日期和来源 URL|
|Time coverage|当前 API 数据集年份：2021、2023、2024、2025；latest observation 2025|
|Primary key|API 文档未声明 SQL 主键。经本次数据验证，观测粒度复合键 `freq + size_emp + nace_r2 + indic_is + unit + geo + time` 在展开表唯一；分析切片唯一键 `geo + year + size_emp`。称为观测键而非官方主键。|
|Missing value definitions|JSON-stat `value=null` 且可附 status；目标分析切片 0 null。结构展开表 null 不得解释成 0。标记定义见 Section 10 和原始 metadata。|
|Transformation steps|解开 JSON-stat 维度→附状态码→筛 `freq=A`, `nace_r2=C10-S951_X_K`, `indic_is=E_AI_TANY`, `unit=PC_ENT`, EU27 代码和三个互斥规模组→添加官方 code label→`time` 重命名 `year`→导出 CSV；另按 `large-small` 计算 pp 差距。原始 JSON 不修改。|

### Processed file columns

|字段|含义|单位/类型|
|---|---|---|
|`freq`|年度频率代码 `A`|分类字符串|
|`size_emp`|规模代码|分类字符串|
|`nace_r2`|活动范围代码|分类字符串|
|`indic_is`|AI 指标代码 `E_AI_TANY`|分类字符串|
|`unit`|比例单位代码 `PC_ENT`|分类字符串|
|`geo`|ISO-like Eurostat 地理代码|分类字符串|
|`year`|API `time` 年份|年字符串|
|`value`|AI 采用企业比例|百分比，0–100|
|`status`|Eurostat observation status；空值为无附加标记|分类字符串|
|`country_name`|geo 官方 label|字符串|
|`enterprise_size_label`|规模代码官方 label|字符串|
|`indicator_label`|指标官方 label|字符串|
|`unit_label`|单位官方 label|字符串|

## 14. Research Question Validation

**数据足以回答一个收窄后的描述性问题：** 在 Eurostat 10 人及以上企业调查总体中，EU27 的 10–49、50–249、250+ 人企业 AI 采用率及其差距在 2021、2023、2024、2025 调查波次如何变化？时间、国家和规模切片覆盖完整，可据此制作四张核心图。

需要把“small”限定为 10–49 人，不可声称包含微型企业；需要使用“调查波次”而不是等距逐年数据；需披露 `b` 断点标记。问卷虽有统一指标代码和标签，但进一步确认跨期问题措辞/抽样估计可比性应查对应年度问卷及详细质量 metadata。

### Persona 与 User Stories 对齐

第一阶段 Persona “Mira，欧盟数字政策分析师”以及三条 User Stories 与此数据能力相符：比较国家×规模、观察差距是否收敛、查明指标定义和缺失。需要将用户需求中 “small firms” 解释为调查的 10–49 人分组。README、应用路径和三条故事已对照官方 rubric 逐项复核；当前证据状态见 `rubric_checklist.md` 与 `stage4a_final_audit_report.md`。

### Official rubric 对照（PDF 已核对）

|检查项|当前状态|说明|
|---|---|---|
|官方 Assignment 3 Part 2 30 项原文及分值|已提取|官方 PDF 第 2–6 页列出五项标准、每项六个二元检查；逐项状态和证据见 `rubric_checklist.md`。|
|研究问题与公开数据可回答性|已验证数据范围|已确认 2021/23/24/25、EU27、三规模比例完整；结论边界为 10+ 人总体和时间断点。|
|Persona 与三条 User Stories|已对照 README 与 app|Mira 与三条标准格式故事记录于 README；应用路线与相应控件/方法说明可供走查。|
|分析质量/不作因果推断|符合描述性分析范围|页面只报告采用比例、百分点差与调查波次变化；也说明数据不能证明强度、影响或因果。|
|至少四张图、视觉家族、直接读取值|四图已实现；家族术语需人工核对|四图依赖真实切片，均有可读数值；PDF 未附 Visual Vocabulary family taxonomy，应查课程材料。|
|至少两个有意义交互、空筛选处理|已实现并本地走查|年份、国家、规模、排序交互改变显示数据；空国家筛选有提示。当前 Stage 4A 浏览器审计记录于 `stage4a_final_audit_report.md`。|
|原始样本、数据字典、可重跑处理脚本、图表追溯|已验证|原始 API 快照、metadata、处理 CSV、字段字典和可重跑脚本齐备；需将最终 Git commit/tag 与公开 URL 补齐。|

上述检查表已由当前存在的官方 PDF 提取。PDF 没有列出 Visual Vocabulary 各 family 的名称/完整 taxonomy，因此 family 命名仍需按课程其他教学材料核对。

## 15. Risks and Limitations

1. 10–49 组不覆盖小于 10 人微型企业；避免将结论泛化到所有规模的“small businesses”。
2. 调查波次不连续，年度间隔不同；不报告未经计算/未定义的同比增长。
3. `b`（断点）可能破坏跨期可比性；对法国、瑞典 2023 和荷兰 2025 重点标注，避免将断点当作真实采用变化。
4. `E_AI_TANY` 衡量至少采用一项定义内 AI 技术，不等于使用强度、生成式 AI 使用或 AI 效果。
5. 比例来自企业调查估计，不是企业级微观记录；数据不提供个体企业识别字段，无法分析单个企业迁移/转变。
6. 2025 国家聚合范围与口径以 Eurostat 当前数据为准；只描述现有观测，不推断采用差异的因果机制。
7. API 无历史版本。若 Eurostat 回修，当前报告数值可能与未来下载略有差异；快照、时间戳、SHA-256 已保存。
8. 官方 PDF 的三项最终提交要求（部署 URL、可解析的 commit/tag、每位组员的 AI provenance）不能单靠本阶段本地应用完成；本阶段不部署、不推送，并且组员身份/贡献详情需由小组补充。

## 16. Recommended Next Steps

1. 审核 Stage 4A 的 rubric 状态、数值解释和断点展示；如要开展排除 `b` 的敏感性分析，应另列为新分析，不改写原始值。
2. 从课程其他教学材料确认 Visual Vocabulary family 的正式名称，并对规模颜色执行正式 CVD 模拟检查。
3. 由真实小组成员补全并自查 AI provenance rows；小组核对 AI disclosure。
4. 在后续获准提交阶段完成部署、公开/共享仓库与 assessed commit/tag，再对最终托管 URL 和指定版本复验。

## 附：文件清单

- `research_proposal.md`：第一阶段方案；本次未修改。
- `data/raw/eurostat_isoc_eb_ai.json`：API 原始响应，保留未修改。
- `data/raw/eurostat_metadata.json`：API 维度说明、类别码和标签、状态解释及快照信息。
- `data/processed/eurostat_ai_adoption.csv`：EU27 × 波次 × 三规模组的 324 条核心观测。
- `data/processed/eu27_aggregate_trend.csv`：EU27 聚合规模比例和百分点差距。
- `data/processed/country_size_gap.csv`：国家/年份规模比例及 Large−Small 差距。
- `data/processed/validation_summary.json`：可机器读取的结构、覆盖、缺失、标记与分析结果摘要。
- `scripts/validate_eurostat.py`：重新下载、保存原始 API 内容、生成 metadata、处理数据及全部统计的脚本。
