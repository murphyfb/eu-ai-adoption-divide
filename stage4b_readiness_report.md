# Stage 4B — Manual Requirements Closure & Deployment Preparation

**项目：** Europe's AI Adoption Divide  
**日期：** 2026-11-28  
**研究问题：** *From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?*  
**范围：** 仅作本地审核、性能准备、文档校正和回归验证。未公开部署、推送 GitHub 或创建提交。`research_proposal.md` 和 Eurostat 原始 JSON 快照均未修改。

> **Stage 4C status note (2026-11-28):** This is a historical Stage 4B snapshot. The student has since confirmed individual completion, classroom Visual Vocabulary confirmation, manual inspection of the three CVD simulation views, and a decision to accept the measured interaction performance without further optimization. Official brief pp. 1–2 specify groups of 4–5 and one submission per group but state no individual-work exception. Ask the teaching team; current statuses and actions are in `rubric_checklist.md` and `stage4c_individual_submission_readiness.md`. The Stage 4B test, CVD and timing evidence remains unchanged.

## 1. Executive Summary

Stage 4B 已完成课程文件核查、色觉模拟补齐、控件响应实测、独立 Python 环境安装、数据再生与一致性检查，并更新了披露和 rubric 证据。当前 30 项官方评分标准审计为 **25 PASS、1 PARTIAL、1 NOT VERIFIED、3 FAIL**。这是证据状态，不是预估得分。

部署准备结论：**NO-GO（暂不进入最终公开部署/提交）**。项目可在本地运行，19 项自动化测试通过；但官方 Visual Vocabulary 分类 #14 尚缺课程材料证据，交互约一秒要求 #21 仍为 PARTIAL，公开部署 #19、可运行的评估版本 #27、真实成员 provenance #28 未完成或无法由本阶段代做。建议先补齐课程 taxonomy 和组员材料，再做授权的部署阶段。

## 2. Stage 4A Issues Recap

|项目|Stage 4A 状态|Stage 4B 处理|
|---|---|---|
|#14 Visual Vocabulary families|NOT VERIFIED|再次检查官方 PDF 与现有课程/项目材料，未发现官方 taxonomy；保持 NOT VERIFIED。|
|#18 色觉缺陷颜色检查|NOT VERIFIED|新增可复现的 protanopia/deuteranopia Machado 模拟和 Brettel tritanopia 模拟，检查实际数据诊断板；更新为 PASS，并保留人因测试限制。|
|#21 交互约一秒|PARTIAL|在新建 Python 3.11 环境浏览器里实测 5 个控件，各 3 次；浏览器端计时高于一秒且包含自动化开销，保持 PARTIAL。另测纯 Python 图形计算耗时。|
|#19 部署 URL <5 秒|FAIL|本阶段禁止公开部署；未伪造 URL 或性能结果。|
|#27 assessed commit/tag|FAIL|没有 Git 仓库/评估版本；本阶段不创建 commit。|
|#28 每位成员 provenance|FAIL|补充 Codex 本阶段实际工作记录；未提供组员名单与个人验证证据，保留待办。|

## 3. Tasks Completed

- 在 `rubric_checklist.md` 复核全部官方 30 条状态、证据与复现方式；#18 的模型说明已修正为真实 tritanopia 模型。
- 创建 `scripts/audit_color_vision.py`、`audit_artifacts/cvd_simulation_results.json` 和数据驱动诊断图 `audit_artifacts/cvd_dashboard_diagnostic.png`；创建只用于本地审核的 `audit_requirements.txt`，没有将模拟依赖加入应用运行依赖。
- 更新 `dashboard_design.md`、README 的 AI 辅助披露草稿及 `ai_provenance_template.csv` 的 Codex Stage 4B 行。没有填充真实成员身份或贡献。
- 创建 `scripts/benchmark_dashboard_compute.py`，区分 Python 数据转换/Plotly 图对象构建与 Streamlit/browser 完整响应。
- 在临时新环境完成安装、`pip check`、pytest、compileall 和浏览器重载检查。
- 从保存的 Eurostat 原始快照重新生成处理数据，并核对输入/输出 SHA-256。

## 4. Visual Vocabulary Results

检查的官方依据是工作区中的 `Assignment 3 Part 2_ Final portfolio.pdf`；当前 PDF 对至少三个 Visual Vocabulary families 有要求，但未提供 taxonomy 名称或映射表。现有图表包括多序列折线图、分组横条图、以零点为基线的正负差距排序图、国家×年份热图。它们对应不同分析任务，但不能据此声称满足官方的三个 family。

因此 #14 为 **NOT VERIFIED**。需由组员提供课程讲义、tutorial 或 Canvas 上的 Visual Vocabulary 分类资料，再将四种图表逐一映射到原文分类。`dashboard_design.md` 仅用描述性图表名称，没有虚构课程分类。

## 5. Colour-Vision Audit

### Method

- Protanopia 与 deuteranopia：Machado, Oliveira & Fernandes (2009)，severity 1.0，线性 sRGB 矩阵变换。
- Complete tritanopia：Brettel, Viénot & Mollon (1997) 模型，通过 DaltonLens-Python 0.1.5 执行。该项不是 Machado severe tritanomaly 近似。
- 比较颜色使用 CIE Lab 的 ΔE76 距离；另外生成包含实际 EU27 趋势、2025 国家规模比较、差距排序与热图值的四面板诊断图。
- 可复现：`python -m pip install -r audit_requirements.txt`，然后 `python scripts/audit_color_vision.py`。
- 依据： [Machado et al. (2009)](https://doi.org/10.1109/TVCG.2009.113)，[Brettel et al. (1997)](https://doi.org/10.1364/JOSAA.14.002647)，[DaltonLens-Python](https://github.com/DaltonLens/DaltonLens-Python)。

### Results

|模拟|Small–Medium ΔE76|Small–Large ΔE76|Medium–Large ΔE76|
|---|---:|---:|---:|
|Protanopia — Machado 2009|109.52|58.17|51.56|
|Deuteranopia — Machado 2009|121.65|55.69|66.18|
|Tritanopia — Brettel 1997|66.26|11.34|62.61|

在 tritanopia 模拟下 Small 与 Large 色差最小（11.34），仅凭颜色不足以确保快速区分。现有编码同时使用：趋势线型与 marker 形状、分组柱纹理、差距正负标签与零基线、热图单元格数值及辅助表。诊断板四个版本均显示直接数值。图像人工检查记录在此；机器结果保存在 JSON。此方法是色觉模拟，不代表参与者研究或正式无障碍认证。

## 6. Interaction Response Tests

在隔离新环境的本地应用页面进行浏览器交互，每项 3 次。计时从控件操作到图表标题/坐标轴出现对应变化，包含浏览器自动化命令调度与页面更新；不是纯粹的真实用户端响应计时。

|交互|三次观测（秒）|验证的变化|
|---|---|---|
|Comparison year|2.1896, 2.8373, 1.9879|国家规模对比图更新年份|
|Trend geography|2.5444, 2.4674, 1.9465|趋势图由 EU27 切换到国家，标题更新|
|Country selection|1.7274, 2.1649, 1.6204|选择/移除国家后对比轴更新|
|Heatmap enterprise size|2.6284, 2.6805, 3.2594|热图所选规模/标题更新|
|Gap ranking order|1.2904, 1.7714, 2.0419|排序控件改变 gap 排列|

独立微基准用 30 次 warm repetitions，测得数据过滤/转换 + Plotly figure construction 中位数：趋势 **59.953 ms**、国家规模对比 **68.972 ms**、差距排序 **53.174 ms**、热图 **58.945 ms**；p90 依次为 71.449、80.008、67.612、70.501 ms。它不包含 Streamlit rerun、传输或浏览器渲染。故 #21 保持 **PARTIAL**：需要在最终托管环境用不含自动化调度的前端计时复测，且官方“about a second”仍未被证明。

## 7. Fresh Environment and Application Check

- Python：3.11.9；独立环境目录位于系统临时目录 `uts36104_stage4b_env`，不属于项目提交文件。
- 从 `requirements.txt` 安装；Streamlit 1.67.0；`pip check` 输出 `No broken requirements found.`。
- 完整回归：`pytest -q` → **19 passed in 5.15s**。
- `python -m compileall -q app.py src tests scripts` 成功，无语法错误。
- 浏览器重载后本地 HTTP 200，页面显示 4 个 Plotly 图表且未发现页面错误提示。此项不是公开托管检查。
- 记录的浏览器视口审核为 1366×768；本阶段重测主要针对控件及新环境，不代表部署环境或所有窄屏设备的验收。

## 8. Data Integrity and Reproducibility

在新的环境中执行 `scripts/validate_eurostat.py`，以已保存 Eurostat JSON 快照为输入，没有重新抓取数据。验证摘要及原有测试再次支持：核心国家级数据 324 行（27 国 × 4 波次 × 3 企业规模）、年份 2021/2023/2024/2025、3 个规模类别、7 条 `b` 时间序列断点；不含 2022 插值。EU27 趋势来自处理包内 Eurostat 发布的聚合值；没有用 27 国简单平均替代。AI 采用率及 Large−Small gap 测试保持通过。

哈希复核（SHA-256）：

|文件|哈希|
|---|---|
|原始 `data/raw/eurostat_isoc_eb_ai.json`|`5C8D7F499BC36B74CBC2E8598FDFF24E5C51087CFFD99D0C829D2B12DA95F9A7`|
|`eurostat_ai_adoption.csv`|`D08CFC468648FDA34178DC2A6AA5BE8237BC12CE670449FBC114052E52EEE2D6`|
|`validation_summary.json`|`99F96C384167AFFAE67A9B4ADEABB35BFBF3116F17F6B350F5F0EFF48D344671`|
|`country_size_gap.csv`|`800952E72DBBF28206930366FA9D9974E2AE70CBD139BA1D8D168831B3EC4D00`|
|`eu27_aggregate_trend.csv`|`F289BC08DE7A1CD01C642901BD9E2FFA14C7292F6CBB138639FC8F36109299B5`|

处理结果与此前记录完全一致，原始快照哈希不变。复现命令：`python scripts/validate_eurostat.py`；本次所有测试命令均从新 Python 环境运行。

## 9. Provenance and AI Disclosure

README 中保留了 Codex 工作范围的事实性披露草稿，说明数据获取、代码、测试、QA 和本阶段 CVD/性能审核；`ai_provenance_template.csv` 也新增了 Codex Stage 4B 工作行及可失败的验证证据。Codex 行的 `group_member_owner` 仍是 `NEEDS GROUP MEMBER OWNER`，因为归属审核需要真实组员确认。

**人工待办：** 以真实名单逐人补充其使用的工具、实际贡献、输出、失败条件明确的验证步骤和结果；核对课程要求的 AI Disclosure 字数/措辞，并由团队确认 README 声明真实反映全组工作。不得复制 Codex 行作为成员贡献。

## 10. Historical Document Consistency Audit

历史阶段文件记录的是其撰写时状态，除非明确说明，不应覆盖成当前叙述：

|文件/位置|历史表述或状态|当前核实情况|建议处理|
|---|---|---|---|
|`research_proposal.md` 开头及后续 rubric 讨论|早期记录官方 rubric 未取得、Visual Vocabulary family 命名待课程确认|后续阶段已找到官方 PDF；taxonomy 仍未在该 PDF/现有材料中找到|按明确要求保持原文件不变；在本报告和当前 checklist 说明历史时点与当前状态。|
|`research_proposal.md` 备选方向、旧 Next Steps|含其他研究问题与“等待选题批准/后续下载”的早期计划|它们属于 Stage 1 提案和当时流程，不是已选定项目问题或当前状态|保留为研究设计历史记录，不当作项目现状。|
|`data_validation_report.md` 中 rubric 后续发现说明|说明报告撰写时 PDF 未列出，之后找到了 PDF|当前文件存在且已逐项审核|准确保留该澄清。|
|`stage3_development_report.md` 的 16 项测试|Stage 3 当时报告的测试数|后续新增测试后 Stage 4B 实际为 19 项|保留历史计数；引用 Stage 4B 报告作为当前结果。|
|`stage4a_final_audit_report.md` 的 18 项测试及 #18 未核验|Stage 4A 截止时证据|Stage 4B 新增 CVD 模型审计和回归测试|保留 Stage 4A 历史结果；当前状态见 checklist 与本报告。|
|`README.md`、`dashboard_design.md`、provenance 表|旧文将 severe tritanomaly 近似说成真实 tritanopia|现已改为 Machado 的 protan/deutan + Brettel 的 true tritanopia，依赖与指标已更新|当前提交材料已修正。|

## 11. Official Rubric Status — 30 Items

每项详细官方原文、项目证据、复现步骤和待办见 [rubric_checklist.md](rubric_checklist.md)。

|#|状态|#|状态|#|状态|
|---:|---|---:|---|---:|---|
|1|PASS|11|PASS|21|PARTIAL|
|2|PASS|12|PASS|22|PASS|
|3|PASS|13|PASS|23|PASS|
|4|PASS|14|NOT VERIFIED|24|PASS|
|5|PASS|15|PASS|25|PASS|
|6|PASS|16|PASS|26|PASS|
|7|PASS|17|PASS|27|FAIL|
|8|PASS|18|PASS|28|FAIL|
|9|PASS|19|FAIL|29|PASS|
|10|PASS|20|PASS|30|PASS|

## 12. Unresolved Manual Tasks

1. 提供并核对课程指定 Visual Vocabulary family taxonomy，将图表映射到至少三个官方 family（#14）。
2. 每位真实组员补全 provenance matrix 行，并独立检查其验证步骤和结果（#28）。
3. 全组审核 AI/Data Disclosure，按课程模板完成个人与小组实际使用情况陈述（#29 当前内容存在但待确认）。
4. 对最终目标主机/浏览器实测交互响应，确认是否达到约一秒（#21）。
5. 后续授权阶段创建可追溯评估版本，启动并验证部署 URL 五秒加载要求（#27、#19）。

## 13. Final Test Results

|检查|结果|
|---|---|
|pytest（独立 Python 3.11 环境）|19 passed in 5.15s|
|pip dependency check|No broken requirements found|
|compileall（app、src、tests、scripts）|成功|
|Eurostat 快照→处理文件重生成|成功；processed SHA-256 与基准一致|
|原始快照完整性|SHA-256 不变|
|本地浏览器 fresh-env reload|HTTP 200；4 图表；无可见页面错误|
|交互控件|5 类控件均触发真实图表变化；耗时测量见第 6 节|
|三类 CVD 模拟|Protanopia、deuteranopia、Brettel tritanopia；JSON 与诊断图已保存|

## 14. Deployment Readiness

**决定：NO-GO for final deployment/submission.** 当前代码和数据包通过新环境回归，适合继续人工审核；但 #14、#21、#27、#28 的证据要求未闭合，#19 明确需要后续公开 URL 测试。不要把本地 HTTP 200 或 Python 微基准表述为部署达标。

此决定不阻止下一步准备工作：先补充课程 taxonomy 和组员实际记录，再由团队决定最终部署环境并重新测量真实用户端时延。Stage 4B 到此停止；未进行部署、Git 推送、提交或提交物打包。

