# UTS 36104 Assignment 3 Part 2 — Research Proposal

> 调查日期：2026-11-28（Asia/Shanghai）。本文件是研究设计与来源核查，不是分析结果。未下载原始数据；记录数、逐列完整性、缺失率均须在获确认后小规模抽样/下载时复核。官方完整 30 项 rubric 未出现在当前工作区或用户消息中；以下按照用户提供的五个评分板块作可行性评估，不冒称逐项核验了未提供的 rubric 原文。

## 1. Executive Summary

推荐研究方向：**欧盟企业 AI 使用率上升是否正在缩小企业规模差距，还是 AI 采用仍由大型企业主导？** 使用 Eurostat `isoc_eb_ai` 中国家×年份×员工规模的 AI 使用比例，分析 2021、2023、2024、2025（以实际可用年份为准）的采用率、规模差距和国家异质性。这个问题能从一个官方调查数据集直接分析，减少跨库拼接带来的口径风险；可用生产率数据做背景对照，但不能据此宣称 AI 导致生产率变化。

备选一：Epoch AI 的训练算力记录能否支持“前沿模型算力增长很快，但估算不确定性及入选规则会改变叙事”的分析。备选二：欧盟企业 AI 采用与劳动生产率是否呈现一致的国家年度关联（明确是生态层面相关，而非因果）。

## 2. Candidate Research Topics

### A. Compute and algorithms — 前沿模型算力的增长是否等于能力进步？

**Research question:** *How has estimated training compute for notable AI models changed since 2010, and how sensitive is the apparent growth trend to model inclusion and estimate confidence?* 中文：2010 年以来知名 AI 模型的训练算力估计如何变化？模型纳入标准与估算置信等级会怎样改变趋势结论？

背景/意义：算力常被用作 AI 进步代理，但并非能力本身。争议点：仅看顶尖模型会显示更陡增长；纳入完整模型、算法效率或不同置信等级后趋势可能不同。对象/范围：公开可识别的机器学习模型，重点比较 2010 年后记录；按发布日期、任务类别、训练 FLOP 与置信度分析。需字段：模型名、发布日期、训练计算量（FLOP）、估算置信度、类别/任务、硬件/训练成本（若可用）。图：log-scale散点、年度中位数与分位带、置信等级分面、计算量翻倍时间。难点：训练计算多为估计、公开披露存在选择偏差、不同模型不可等价视为能力。Streamlit：适合，支持日期/类别/置信等级过滤与点选模型。

候选源：Epoch AI AI Models CSV（详细见第4节）；Our World in Data “Computation used to train notable artificial intelligence systems”（CSV/API，见来源）。两者都有模型/年份/算力概念，但 OWID 指标数据经过筛选与整理，必须比较模型实体和 FLOP 口径；优先单源分析，不直接拼接算均值。

### B. Adoption versus productivity — 采用 AI 的国家是否同步出现更快劳动生产率增长？

**Research question:** *Across EU countries and industries, do higher enterprise AI adoption rates coincide with stronger labour-productivity growth, or is the relationship uneven by firm size and sector?* 中文：欧盟国家/行业中，企业 AI 采用率更高是否同时伴随更强劳动生产率增长？这种关联是否因企业规模、行业而异？

背景/意义：政策叙事常从 AI 投入推断生产率回报。争议点：正相关可以解释为互补收益，也可能是高生产率企业更有资源采用 AI，或由产业结构、资本投入等共同因素驱动；宏观指标还会掩盖企业内部差异。对象/范围：EU 国家、可匹配的年度及 NACE 行业，约 2021 起；只作描述性/相关性分析。数据：Eurostat AI 企业比例、Eurostat 劳动生产率、行业与国家代码、时间。图：国家年度散点/趋势、行业分面、采用率与生产率变化四象限、规模分层条图。难点：AI 调查与国民账户粒度、行业口径和年份未必完全匹配；两年一轮调查；生态谬误与混杂。Streamlit：适合但需空匹配处理。

候选源：Eurostat `isoc_eb_ai` 与 `nama_10_lp_ulc`（第4节）。同为 Eurostat 国家、年度、行业编码较利于匹配，但只有严格交集可连接；采用率按企业数、生产率按产出/工时等统计单位不同，不可直接相乘或作因果推断。

### C. Talent and geography — AI 人才需求和人才存量是否聚集在相同国家？

**Research question:** *Do countries with a higher share of AI-skilled workers also show stronger AI job-posting demand, and how stable is that geography from 2021 onward?* 中文：AI 技能人才占比更高的国家，是否也有更强的 AI 岗位需求？自 2021 年以来这种地理格局是否稳定？

背景/意义：人才供给和招聘需求共同影响创新能力，但线上职位与职业档案只能观察平台覆盖到的人。争议点：高岗位份额可能代表人才短缺/招聘热度，或只是职位平台覆盖、产业构成不同；迁移净流入也不等于人才绝对量。范围：可用国家、月度/年度以及 2021 起迁移数据。字段：国家代码、年月、AI talent/skill share、AI postings share、迁移流量、总成员/岗位基数（若公布）。图：地图、国家×月份热图、供需象限散点、迁移流向图。难点：平台偏差、指标定义差异、时间粒度和 API 访问条件。Streamlit：适合，国家/时间筛选有意义。

候选源：OECD.AI LinkedIn 数据；IMF Jobs and Productivity 数据集（数据集页面/API）。两者可能共享国家与时间，但指标来源/定义不同；需要验证国家码、底层时间粒度、可下载字段及许可证后再联结。若 IMF 数据覆盖/授权不明，则分别分析。

### D. Energy and water — 数据中心用电的增长是否已足以改变电力系统负担？

**Research question:** *How has data-centre electricity use changed relative to total electricity demand in regions with available measurements, and how much of that change can public data attribute specifically to AI?* 中文：有数据的地区中，数据中心用电相对总电力需求如何变化？公开数据能把多少变化明确归因于 AI？

背景/意义：AI 算力基础设施依赖数据中心，能源外部性成为政策议题。争议点：总数据中心负荷快速增长不意味着 AI 是唯一原因；预测值与实测值并不等价。范围：IEA地区估计/全球预测以及具备国家统计的地区。字段：用电量、总需求、年份、地区、实测/情景。图：用电时间序列、占比条形、情景扇形带、区域对照。难点：IEA部分文件受使用条款/账号限制；国家颗粒度有限；水数据更零散；AI专属负荷难识别。Streamlit：可做，但下载许可和数据粒度是前置风险。

候选源：IEA Energy and AI XLSX（需免费账号/条款核实）与 IEA 2026 数据中心用电图表（页面标 CC BY 4.0，但当前页面提示图表数据不提供下载）；Our World in Data 数据中心电力占比 CSV 为派生替代源。不可把预测值与历史实测直接拼成一条无标识曲线。

### E. Concentration — 前沿 AI 公司的资金/算力资源是否集中于少数企业？

**Research question:** *Has the concentration of reported funding, compute spending, and revenue among tracked frontier-AI companies changed over time, and does the answer depend on the resource measured?* 中文：被追踪的前沿 AI 企业中，融资、算力支出和收入是否越来越集中？结论是否取决于衡量的资源？

背景/意义：集中度涉及创新竞争与基础设施控制。争议点：以收入、融资或算力计算，领先者未必相同；数据库只跟踪部分前沿公司，披露者偏差可能使集中度过高/过低。范围：Epoch AI 纳入的前沿公司及其有报告的年份。字段：公司、报告日期、融资轮/金额、收入、算力支出、员工、使用量；金额需统一币值/年份。图：年度 top-1/top-5份额、HHI（只在总体覆盖合理时）、公司资源分布堆叠图、融资/算力对照散点。难点：样本并非全市场、缺报非随机、估算与披露口径混合。Streamlit：适合，指标切换和时间窗交互明确。

候选源：Epoch AI AI Companies 多张 CSV；Stanford AI Index Economy/国家投资指标。国家层投资数据不能充当企业层分母；两源最多作为企业与国家宏观对照，不可直接拼成企业明细。

### F. Public discourse versus measured capability — AI 乐观情绪是否随能力指标一起变化？

**Research question:** *Across countries and years covered by comparable surveys, does public optimism about AI move with measured AI capability/activity, or do the two show persistent divergence?* 中文：在可比调查覆盖的国家和年份中，公众对 AI 的乐观态度是否与可观测的 AI 能力/活动同步变化，还是持续背离？

背景/意义：公众理解和政策支持可能不同步于技术测量。争议点：乐观与能力的跨国关联会受收入、媒体、调查措辞和产业发展影响；“能力”没有单一指标。范围：Stanford AI Index Opinion 国家年度调查与可选国家 AI 活动指标，限制在国家/年份交集。字段：调查题目、回答比例、国家、年份；能力侧可选论文/模型/基准指标。图：国家配对散点、分歧象限、态度时间线、指标标准化对照。难点：问卷跨年/跨国可比性、调查微观数据未必开放、能力测度选择性。Streamlit：适合但数据可比性风险较高。

候选源：Stanford AI Index Public Opinion（报告与原始调查链接需逐题核查）；OWID/CSET 国家 AI 论文或专利指标（CSV）。国家代码可以标准化，但调查国家年份与活动数据需内连接；论文数是活动量而非能力，不能将两者概念等同。

## 3. Research Question Comparison

|候选|明确对象/范围|争议性|可回答性|主要论证边界|
|---|---|---:|---:|---|
|A 算力与模型|可追踪模型，2010后|高|高|算力不等于能力，估计不确定|
|B 采用与生产率|欧盟国家/行业/年份|高|中高|只支持相关，不支持因果|
|C 人才与地理|国家月度/年度|高|中|平台代表性有限|
|D 能源负荷|有测量的全球区域|高|中|数据中心负荷不专属于 AI|
|E 企业集中度|Epoch追踪企业|高|中|样本覆盖和缺失报告偏差|
|F 舆论与能力|调查国家/年份交集|高|中低|调查比较性及能力定义|

## 4. Dataset Investigation

以下两项/候选主题是可用于后续调查的候选数据源。网页/接口存在已核实；除另行注明，数据行数、字段非空比例尚未实取，不能视为已完成数据质量审计。

### 4.1 Eurostat — AI 使用率 `isoc_eb_ai`

- 发布方/页面：[Eurostat Dataset `isoc_eb_ai`](https://ec.europa.eu/eurostat/web/products-datasets/-/isoc_eb_ai)；[Data Browser](https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai/default/table?lang=en)
- 下载/API：网页“Download data”；Eurostat REST API 支持 TSV、JSON-stat、SDMX-CSV。原始请求可由官方 API 文档的 dataset code 查询：[API 文档](https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction)。入口示例：`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ai?lang=en&format=TSV`（上线可用性/请求参数须试取验证）。
- 格式：TSV、JSON-stat、SDMX、网页导出表；Python 可用 pandas/read_csv 或 API 客户端。
- 时间：近年企业 ICT 调查；变量摘要显示 2021、2023、2024、2025 等调查年，非必然每年连续。
- 频率：Eurostat API 数据库如有新版本每日两次同步；指标调查通常按年度收集，但 AI 专项调查年需按表值核实。
- 字段：`freq`频率、`geo`国家/地区、`TIME_PERIOD`年份、`sizeclas`雇员规模、`indic_is`AI使用指标、`unit`单位（实际维度代码需按数据结构 API 查）；指标示例“使用至少一种 AI 技术的企业”。单位百分比企业。
- 覆盖与量：欧盟及相关国家，国家×年×规模×指标的长表；精确行数未验证，网页产品元数据爬取未返回记录数。
- 许可/API Key：Eurostat 官方公开统计 API，不需 API key；重用注明来源/具体许可按 Eurostat reuse notice 核实。数据更新时间并非历史版本冻结，保存下载快照及访问日期。
- 限制：统计对象通常为 10 人及以上企业；小微企业缺失；AI 技术仅按调查定义，采用不代表使用强度/效果；调查年份并非严格年年完整。

### 4.2 Eurostat — 劳动生产率 `nama_10_lp_ulc`

- 发布方/页面：[Eurostat dataset 页面](https://ec.europa.eu/eurostat/databrowser/view/nama_10_lp_ulc/default/table?lang=en)，[数据产品/指标说明](https://ec.europa.eu/eurostat/databrowser/view/tesem160/default/table?lang=en)。
- 下载/API：使用上述 Eurostat REST API，dataset code 改为 `nama_10_lp_ulc`，TSV/JSON-stat；[API说明](https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction)。
- 格式/频率/许可/API key：机器可读 TSV、JSON-stat 等；年频（数据集还包括其他频率/指标组合，须筛选）；公开 API 不需 key；按 Eurostat reuse 条款注明来源。
- 时间：含多年年度序列；本研究仅保留与 AI 调查年份的交集，准确起止依查询筛选确认。
- 字段与单位：地理 `geo`、年 `TIME_PERIOD`、国民账户指标 `na_item`、单位 `unit`、调整类型等维度；劳动生产率可按每工时/每就业者指标，常见指数为 EU27=100，也可有增长率或 PPS 单位。选择一个定义贯穿分析。
- 量：国家×年×指标×单位多维表，具体观测数未实取。
- 限制：国民账户为宏观/行业统计，与企业 AI 样本不是同一分析单位；行业分类修订与生产率调整口径必须固定；国家总体生产率变化有大量共同原因。

### 4.3 Epoch AI — AI Models

- 发布方/页面：[数据说明](https://epoch.ai/data/ai-models-documentation)、[下载说明](https://epoch.ai/data/ai-models-documentation/downloads)、[记录字段](https://epoch.ai/data/ai-models-documentation/records)。
- 实际 CSV：`https://epoch.ai/data/all_ai_models.csv`；另有页面提供 notable/frontier/large-scale 子集下载。
- 格式：CSV，Python `pd.read_csv(url)`；更新近每日/每周增补，下载页标注更新日期。
- 时间：模型发布日期跨多个年代；截至调查页面 2026-11-24 更新（页面显示）。
- 字段：模型名、发布日期、训练计算 FLOP、参数量、训练数据集大小、硬件/训练时间等；置信度字段对估计值做等级说明。具体列名随文件版本核验。
- 量：记录字段页显示 3,731 条模型记录中某字段有 809 条可用值，非总行数；CSV 总行数未下载核实。
- 单位：FLOP、参数数量、训练数据量等；币值为 2023 USD 的训练成本字段（若选用）。
- 许可：CC BY（署名）；不需注册/API key。限制：研究者人工汇集，覆盖不完整；置信等级可跨最高 30 倍误差范围；发布日期/算力可能缺失；模型选取规则会造成选择偏差。

### 4.4 Our World in Data — notable 模型训练计算

- 页面：[Computation used to train notable artificial intelligence systems](https://ourworldindata.org/grapher/computation-used-to-train-notable-artificial-intelligence-systems)
- 下载：OWID Grapher CSV/JSON metadata 通用地址形式：`https://ourworldindata.org/grapher/computation-used-to-train-notable-artificial-intelligence-systems.csv?v=1&csvType=full&useColumnShortNames=false`（此 exact endpoint 未从页面逐项打开验证，使用前需确认）；通常 CSV 含 Entity、Code、Year、指标值。
- 格式/许可：CSV、ZIP/JSON metadata；OWID制作内容 CC BY，但原始资料条款仍适用；无需 key。
- 时间/频率：模型发布日期按事件记录（非均匀年频）；具体界限和行数未核实。
- 单位：训练 FLOP。限制：经过筛选，主要是 notable systems；与 Epoch 全量模型不等价，统计单位可能是系统而非模型。

### 4.5 OECD.AI LinkedIn AI Talent / Hiring

- 发布方/页面：[OECD.AI LinkedIn data说明](https://oecd.ai/en/linkedin)、[伙伴数据方法说明](https://oecd.ai/en/partner-data-methodological-note)。
- 数据入口：页面交互图表及指标筛选；可见性依页面下载控件/合作数据权限，**可直接批量下载的原始文件/API与许可在本次网页核查中未确认**。不能保证可直接用 Python 重现，列为条件来源。
- 字段/单位：按国家/月的 AI job posting share；职位判定基于至少两项 AI 工程技能或 AI 职业。AI talent concentration 以 LinkedIn AI 人才相对会员数计算；迁移由个人资料自报地点变动，2021 起。
- 覆盖/更新/记录量：数据页面展示的国家、月份依具体图表；全量时间界限、行数与更新频率未从页面确认。可能需网站交互下载；API key/注册要求未确认。
- 限制：LinkedIn 市场覆盖不是劳动力普查；国家覆盖/职业编码变化影响比较。只作为备选，不在未确认下载和许可前纳入最终必需数据。

### 4.6 IMF Jobs and Productivity

- 发布方/页面：[IMF 数据集](https://data.imf.org/en/datasets/IMF.STA:AI_HUB_AI_JOBS)；页面说明覆盖国家、行业和职业的 AI 技能需求、AI 职位份额与岗位分布，并提供 API/Download 入口。
- 格式/字段/时间/许可：门户提供 View Data、Download、API，但精确文件格式、许可、完整期间、数据量、列名、API 访问与 key 要求在本次页面核查中未确认。**需打开门户实取核验**。不能据数据集名称推断它和 OECD 指标同口径。

### 4.7 IEA Energy and AI / OWID 电力份额

- IEA 页面：[Energy and AI 数据产品](https://www.iea.org/data-and-statistics/data-product/energy-and-ai)，[Data centre electricity consumption 2015–2025](https://www.iea.org/data-and-statistics/charts/data-centre-electricity-consumption-2015-2025)。
- 文件：IEA Energy and AI 页面标有 XLSX，更新 2025-06-16，包含全球/区域装机容量、PUE、负载因子、电力消耗。产品使用 IEA 非 CC 材料条款；下载要求创建免费账号/连接，需遵守其条款；是否可在作业中再分发待核实。精确文件下载 URL、记录数量/字段表未确认。
- IEA 2026 chart：页面标示 CC BY 4.0 与 2015–2025，但页面同时显示“data from this chart is not available for download”，不能作为已确认 CSV 原始源。
- 可替代：[OWID 数据中心电力需求占比](https://ourworldindata.org/grapher/data-centers-share-electricity-demand)。图页可下载 CSV/JSON/README，数据按 IEA 数据中心用电除以 Ember 总电力需求构造；单位百分比，总体年份页面覆盖 2020 起（确切年度待查）。OWID 可视化代码 CC BY；底层供应方条款适用。不是 AI 专属用电；是派生指标。

### 4.8 Epoch AI Companies — 企业资源集中

- 页面：[Epoch AI companies 数据表](https://epoch.ai/data/ai-companies?view=table)、[文档](https://epoch.ai/data/ai-companies-documentation)、[下载说明](https://epoch.ai/data/ai-companies-documentation/downloads)。
- 实际文件：`https://epoch.ai/data/ai_companies.csv`；子表 `https://epoch.ai/data/ai_companies_compute_spend.csv`、`.../ai_companies_funding_rounds.csv`、`.../ai_companies_staff_reports.csv`、`.../ai_companies_revenue_reports.csv`、`.../ai_companies_usage_reports.csv`；整包 `https://epoch.ai/data/ai_companies.zip`。
- 格式/获取：CSV/ZIP，Python可直接读；文档称日更；CC BY，署名；不需 key。
- 字段/单位：公司实体、日期、收入、融资、员工、算力支出和使用等报告；不同子表粒度不同，金额币种/报告日期需以实际列说明为准。
- 时间/数量：前沿 AI 公司报告，年份跨度与行数未实取；不是完整公司普查。
- 限制：只涵盖 Epoch 追踪的部分公司；企业披露频率和数据可得性差异大；汇总集中度需给出样本边界，不能代表整个 AI 市场。

### 4.9 Stanford HAI AI Index Global AI Vibrancy

- 页面：[Global AI Vibrancy Tool](https://hai.stanford.edu/ai-index/global-vibrancy-tool)。页面说明：36国、排名 2017–2024，23 指标/7 pillars；指标时间工具可覆盖 66 国/39项 metrics；用户可改变权重。
- 下载/许可/字段/频率：网页交互工具可视化并提供指标探索；具体原始下载 URL、批量格式、许可和各指标逐列字典未由本次抓取确认。属聚合指数，权重可变；不得把排名作为原始观测值。需后续手动核实下载能力。

### 4.10 Stanford AI Index Public Opinion / OWID-CSET publications

- 页面：[Stanford AI Index Public Opinion 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report/public-opinion)。调查报告汇总对 AI 影响、益处/风险、隐私/公平等回答；公开页面以报告图表为主。本次未确认完整问卷微观数据、下载文件、样本量、逐波国家年份、许可/API；因此不能先行承诺可进行逐受访者分析。
- 备选对照：[OWID AI 学术论文 CSV页面](https://ourworldindata.org/grapher/annual-scholarly-publications-on-artificial-intelligence)。网页核实字段概念为国家、年份、论文数；范围 2016–2024，年度，单位 publications；CSV + JSON metadata URL：`https://ourworldindata.org/grapher/annual-scholarly-publications-on-artificial-intelligence.csv?v=1&csvType=full&useColumnShortNames=false`。来源 CSET/ETO，OWID 有 minor processing；公开可由 Python 读取，OWID 页面 CC BY但源数据条款适用。记录数量未核实。限制：只覆盖英文标题/摘要，中文研究覆盖不足，近年有数据滞后；论文数量衡量科研活动，并非模型能力。

## 5. Data Compatibility Assessment

|组合|连接键/依据|可回答内容|判断与风险|
|---|---|---|---|
|Eurostat AI adoption + productivity|国家 `geo` + 年份；如都提供 NACE 行业再加行业码|国家/行业层面采用率与生产率是否共变|可做严格交集内连接。统一年份和行业版本；单位分别为企业占比与生产率指数/增长率，不做直接数值相减。国家/行业数和有效匹配数须下载后报告。|
|Epoch Models + OWID compute|模型名/发布日期（可能缺 ID）|检查选择样本或估计方法如何影响趋势|不建议原始合并：OWID notable systems 是筛选集、系统粒度可能不同；可用重叠模型做敏感性验证，报告匹配率后分别作图。|
|OECD LinkedIn + IMF jobs|ISO 国家码 + 年/月（视各自公开字段）|人才供给与职位需求的同向性|目前缺少对 IMF 格式/定义/期间和 OECD 全量导出的确认，标为未验证；确认前分开分析。职位 share 与 talent share 分母不同。|
|IEA + OWID data-centre share|地区/国家、年份，但 OWID份额已用IEA负荷和Ember电力需求构造|数据中心负荷占电力需求比例|不可再把分子重复当两份独立证据；若需构造比例要确认同年、地区、单位及能源定义。情景预测必须区分实测/估计。|
|Epoch companies + Stanford GVT|公司总部国/年份到国家/年份（可能）|企业样本资源表现与国家AI环境的背景关联|不能将公司表汇总与国家指数当作同层级全集；仅可国家年度汇总后探索性对照，需覆盖国家、时间和币值口径核验。|
|AI Index opinion + OWID publications|国家规范码、调查年份与年度出版年|舆论指标和科研活动是否共变|须以国家-年交集为单位；若调查只发布少数年份/不同题目，不插值。出版活动不等于技术能力。|

所有合并在处理阶段须报告：键唯一性、重复数、国家代码映射、时间交集、单位与分类修订、缺失值、left/inner join 行数变化。预估观测数当前均未核实，不能虚报有效样本量。

## 6. Weighted Evaluation Matrix

分数 1–5；技术实现难度分数越高越容易。加权总分 = Σ（分数/5 × 权重），满分 100。数据可获得性高分表示存在具体可读入口；未知许可/下载风险会扣分。

|排序|主题|数据可得 25%|争议 20%|可组合 15%|分析深度 15%|可视化 15%|实现容易 10%|加权总分|
|---:|---|---:|---:|---:|---:|---:|---:|---:|
|1|AI采用与生产率关联|5|5|4|5|5|2|91|
|2|模型训练算力|5|5|3|4|5|4|89|
|3|欧盟企业采用差距（采用主线）|5|4|4|4|5|4|88|
|4|前沿企业资源集中|4|5|3|4|5|3|82|
|5|数据中心能源|3|5|3|4|5|2|75|
|6|人才地理|3|4|3|4|5|2|71|
|7|舆论与能力|2|5|3|4|5|2|70|

说明：按加权总分从高到低排序。AI采用与生产率关联分数计算为 5×25%+5×20%+4×15%+5×15%+5×15%+2×10%=91。推荐主线并非得分最高：它的主要优势是一个官方调查数据集能直接支撑核心问题，并允许按国家/企业规模/年份设计交互；生产率主题虽然得分更高，但分析易受生态偏差/混杂影响，因此将其留作非因果的备选探索。主题分数是研究设计判断，不是评分结果。

**分值依据简述：** Eurostat adoption 和生产率入口明确，公开 API，因此数据得分高；前沿算力/集中问题争议强但样本有选择性、公司表缺失使可组合分较低；能源和人才来源可见，但 IEA 条款/粒度、IMF与LinkedIn导出和授权仍需确认；公众问卷下载性最不确定，故可获得性最低。生产率分析虽数据入口可靠，但严格设计需要控制混杂、解释生态偏差，技术分低。

## 7. Recommended Research Topic

### 7.1 主题与研究问题

**Topic:** 欧盟企业 AI 采用的规模差距：扩散是否普惠？

**English RQ:** *From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?*

**中文：** 2021–2025 年间，欧盟企业 AI 采用是否逐渐扩展到不同规模企业，还是大型企业与小型企业之间的采用差距仍然存在甚至扩大？年份以 Eurostat 实际可用调查期为准；不可用年份不得插值。

### 7.2 理由与目标用户

使用官方、明确量化的“采用企业占比”，范围限定 EU 企业调查，可以把“AI增长”改写为公平扩散问题。按规模、国家、调查年份直接切分，适合面向政策和商业读者的叙事。第二数据源只用于解释背景，不影响核心分析的可复现性。

**Persona：** 欧盟数字政策分析师（“Mira”），需要判断中小企业是否跟上 AI 采用，以便设计数字技能/基础设施支持；熟悉百分比和国家对照，但不应被无因果依据的宏观推断误导。

### 7.3 User Stories（官方常用格式）

1. *As an EU digital-policy analyst, I want to compare AI adoption rates by enterprise size across countries, so that I can identify where smaller firms may need targeted support.*
2. *As a small-business adviser, I want to see whether the large–small enterprise adoption gap is narrowing over survey waves, so that I can distinguish broad diffusion from growth led mainly by large firms.*
3. *As a researcher, I want to inspect indicator definitions, survey years, and missing country-size cells, so that I can judge whether a cross-country comparison is genuinely comparable.*

### 7.4 数据与连接

**主数据：** Eurostat `isoc_eb_ai`。按 `geo × TIME_PERIOD × sizeclas × AI indicator` 整理长表；分析“至少使用一种 AI 技术”的企业百分比。每年/地区的原始值、注释和缺失状态全部保留。

**辅助数据（可选）：** Eurostat `nama_10_lp_ulc` 的劳动生产率每工时指标，仅用于折叠式“宏观背景”视图，不作为 AI 效果证据。按 `geo + TIME_PERIOD (+ NACE)` 内连接；若年/行业交集太少，完全不合并，改作独立背景图。人口/企业总数只有在存在符合口径的统计表后才可用，当前不纳入方案。

**字段字典最低项：** 原字段名、显示名、含义、数据类型、单位、分类值、缺失含义、来源 URL、下载日期、变换公式。建立来源快照和处理脚本，保证图中数字可追溯。

### 7.5 预计统计分析（不预写结果）

- 逐国家×规模×调查波次的采用比例和变化百分点。
- 大企业与小企业采用差：百分点差和比率；中型企业用于观察梯度。
- 国家分布的中位数、四分位距和排名变化，标明覆盖国家数。
- 可选趋势：只对连续可比的实际波次做差分；不对缺年份线性插值。
- 可选探索性散点：国家总体AI采用率 vs 劳动生产率水平/变化，标注相关系数及有效 N，并清楚说明非因果、受混杂影响。

### 7.6 可视化设计

1. **规模分组点图/区间图**：每国显示小/中/大型企业采用比例，直接标注数值；支持国家排序。
2. **斜率图**：首末可比调查波次显示规模采用率变化，突出差距变化。
3. **国家×年份热图**：展示小企业采用率（或固定规模组）；标示缺失而非填零。
4. **规模差距条形图**：各国大企业减小企业的百分点差，中心线为零；对负值同样可见。
5. **可选散点图**：仅当匹配的生产率数据覆盖合理时，展示采用率与生产率（非因果）关系及可见国家标签。

四种核心图涵盖比较、时间、分布/关系等视觉任务；可视化家族可覆盖 position、change over time、distribution、relationship（依课程 Visual Vocabulary 的实际分类命名复核）。每张图使用数据标签/表格模式确保数值无需 hover 才能读取。

### 7.7 交互与预期结论类型

至少两个交互：年份/调查波次选择；国家多选与规模组切换；另加指标选择（any AI vs 技术类型）及“显示可比国家”开关。空筛选显示解释性提示和重置控件。预期只能得出：哪些规模/国家采用率较高、差距变化方向与跨国异质性、结果对指标选择是否敏感；不能证明采用提高了生产率，也不能推断单个企业采用决策。

## 8. Persona and User Stories

Persona 与三个 stories 见第7.2–7.3节。它们分别支持地理定位、差距跟踪、方法透明度，后续可映射到相应筛选器/视图并在用户测试中检查是否完成任务。

## 9. Proposed Visualisations

核心四图见第7.6节。至少三个可视化家族要求可行性高；最终应按课程所给 Visual Vocabulary 对四图标注分类，避免仅因图表种类不同而误称为不同家族。无需 hover 的数值读取通过标记标签、表格/下载明细实现。

## 10. Proposed Interactions

波次选择、国家多选、企业规模切换、指标定义切换、图表排序。互动应改变分析判断（差距和异质性），而非纯装饰。计算量小，数据只需几十国家的长表，预期快速加载；Streamlit 初次加载可读本地处理后 CSV，不必每次请求远程 API。

## 11. Data Limitations

- 企业调查范围、企业规模阈值及行业排除项须以 Eurostat metadata 为准；小于 10 人企业可能未覆盖。
- 调查年份并非必然连续；不插值，按实际波次比较。
- 使用“至少一种 AI 技术”无法测出使用深度、质量、生产率效果或具体生成式 AI 使用。
- 国家总体比较受产业结构、收入、数字基础设施等影响；不做因果陈述。
- Eurostat 最新数据库会回修，必须保存原始快照、metadata、访问日期与代码版本。
- 跨国估计可能有置信区间/保密抑制值，处理前读取 flags。
- IEA、OECD/IMF 和 Stanford 辅助来源的下载/许可/完整行数存在未确认事项，不能假设可重分发。

## 12. Risks and Mitigation

|风险|缓解措施|
|---|---|
|AI指标或年份覆盖不足|先验证 `isoc_eb_ai` 各维度和调查年份；RQ以实际年份为准，不填补不存在的年份。|
|类别定义改变|保存每期 metadata；固定可比指标，对比前检查问卷定义。|
|国家/规模单元缺失|保留缺失标记，报告有效国家 N；筛选后无值时显示空状态。|
|生产率误读为因果|核心标题只问规模扩散；生产率为可选探索性对照，标明分析单位与混杂。|
|图表不满足课程家族/可读性要求|按正式课程词汇表逐图映射；数值标签、表格模式、色盲安全配色。|
|来源修订导致无法复现|保存原始下载和 SHA256、Data Dictionary、Pandas 清洗脚本、变换日志。|
|评分要求与当前描述有差异|进入应用开发前将最终 proposal 与课程完整 30 项 rubric 逐条映射。|

## 13. Source References

1. Eurostat, [Artificial intelligence by size class of enterprise (`isoc_eb_ai`)](https://ec.europa.eu/eurostat/web/products-datasets/-/isoc_eb_ai), [Data Browser](https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai/default/table?lang=en)。访问 2026-11-28。
2. Eurostat, [Labour productivity and unit labour costs (`nama_10_lp_ulc`)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_lp_ulc/default/table?lang=en)。访问 2026-11-28。
3. Eurostat, [Statistics API introduction](https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction)。访问 2026-11-28。
4. Epoch AI, [AI Models documentation](https://epoch.ai/data/ai-models-documentation), [Downloads](https://epoch.ai/data/ai-models-documentation/downloads), [Records](https://epoch.ai/data/ai-models-documentation/records), [CSV](https://epoch.ai/data/all_ai_models.csv)。访问 2026-11-28。
5. OWID, [Computation used to train notable AI systems](https://ourworldindata.org/grapher/computation-used-to-train-notable-artificial-intelligence-systems)。访问 2026-11-28。
6. OECD.AI, [LinkedIn data](https://oecd.ai/en/linkedin), [methodological note](https://oecd.ai/en/partner-data-methodological-note)。访问 2026-11-28。
7. IMF, [Jobs and Productivity Dataset](https://data.imf.org/en/datasets/IMF.STA:AI_HUB_AI_JOBS)。访问 2026-11-28。
8. IEA, [Energy and AI dataset product](https://www.iea.org/data-and-statistics/data-product/energy-and-ai), [data-centre chart](https://www.iea.org/data-and-statistics/charts/data-centre-electricity-consumption-2015-2025)。访问 2026-11-28。
9. OWID, [Share of electricity demand used by data centres](https://ourworldindata.org/grapher/data-centers-share-electricity-demand)。访问 2026-11-28。
10. Epoch AI, [AI Companies data table](https://epoch.ai/data/ai-companies?view=table), [documentation](https://epoch.ai/data/ai-companies-documentation), [CSV bundle](https://epoch.ai/data/ai_companies.zip)。访问 2026-11-28。
11. Stanford HAI, [Global AI Vibrancy Tool](https://hai.stanford.edu/ai-index/global-vibrancy-tool), [AI Index Public Opinion 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report/public-opinion)。访问 2026-11-28。
12. OWID, [Annual scholarly publications on AI](https://ourworldindata.org/grapher/annual-scholarly-publications-on-artificial-intelligence)。访问 2026-11-28。

## 14. Next Steps

1. 请确认推荐主题或选择备选主题。
2. 确认后再下载 Eurostat 两个数据集的小样本/必要切片，核验 schema、记录数、flags、缺失值、国家和年份交集；本阶段不下载原始数据。
3. 若批准生产率作为辅助分析，先核验行业/国家粒度匹配和统计口径，不匹配则拆开呈现。
4. 将课程完整 rubric 与四张图的 Visual Vocabulary 分类逐条对齐，再进入数据处理及 Streamlit 实现。
