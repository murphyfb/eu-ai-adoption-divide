# Europe's AI Adoption Divide

## Research question

From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?

This is arguable: the published EU27 rates rise across size groups while the large–small percentage-point gap widens. The dashboard lets readers inspect country-level exceptions and Eurostat break flags before deciding how broadly to interpret the pattern.

## Persona

**Mira — EU Digital Policy Analyst.** Mira compares adoption by country and enterprise size to understand where smaller businesses may need support, while separating observed differences from causal explanations.

## User stories

1. **As an EU digital-policy analyst, I want to compare AI adoption rates by enterprise size across countries, so that I can identify where smaller firms may need targeted support.**
2. **As a small-business adviser, I want to see whether the large–small enterprise adoption gap is narrowing over survey waves, so that I can distinguish broad diffusion from growth led mainly by large firms.**
3. **As a researcher, I want to inspect indicator definitions, survey years, and missing country-size cells, so that I can judge whether a cross-country comparison is genuinely comparable.**

## Individual project status

The student confirms that this project was completed independently, with no other student contributors. The student's name is not recorded in this workspace and must be added by the student where required. The official brief states that Assignment 3 groups consist of **4–5 students**, that groups are allocated and final, and that one portfolio is submitted per group. The brief does not document an individual-submission exemption. The student must confirm with the teaching team whether this individual submission is permitted; this README does not claim an exemption.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The app reads the checked-in Eurostat raw snapshot and processed CSVs under `data/`. It does not call the API at app startup.

## Data and methods

- Source: Eurostat `isoc_eb_ai`, DOI `10.2908/isoc_eb_ai`.
- Survey waves: 2021, 2023, 2024 and 2025; no 2022 observation is present and none is interpolated.
- Small: 10–49 persons employed; Medium: 50–249; Large: 250+.
- Adoption is the percentage of enterprises using at least one of Eurostat's listed AI technologies (`E_AI_TANY`, `PC_ENT`). It is not an intensity or impact measure.
- The displayed size gap is Large minus Small, in percentage points. `† b` identifies a Eurostat break-in-series flag.
- The EU27 series is Eurostat's published aggregate, not a simple mean of 27 country rates.
- Comparisons are descriptive and do not establish causes.

See [data_validation_report.md](data_validation_report.md), [data_dictionary.md](data_dictionary.md), [dashboard_design.md](dashboard_design.md), and [stage4c_individual_submission_readiness.md](stage4c_individual_submission_readiness.md).

## Tests and data regeneration

```powershell
pytest -q
python scripts/validate_eurostat.py
```

The validation script preserves an existing `data/raw/eurostat_isoc_eb_ai.json` snapshot and regenerates the processed outputs from it. It downloads from Eurostat only when no raw snapshot is present. The latest recorded regression run in an isolated Python 3.11 environment passed **19 tests**; see the Stage 4B/4C reports for exact run evidence.

## Individual contribution and AI use disclosure — draft for student review

I completed this project independently. I selected and confirmed the research direction, question, dataset and analysis scope; I set the project requirements and decisions. I also confirm that I reviewed the normal and three colour-vision simulation views and judged the enterprise-size categories distinguishable, and that I chose to accept the measured interaction performance without further optimization. My name and any additional personal work not evidenced in the project record must be added or corrected by me before submission.

OpenAI Codex assisted with source investigation; Eurostat acquisition, data processing and validation scripts; Streamlit, Pandas and Plotly implementation; automated tests; project documentation; and Stage 4A/4B/4C quality reviews, including CVD simulation and interaction measurement. I did not write Codex-generated code myself. The figures and reported statistics are calculated from the saved Eurostat source data using the documented transformations. No synthetic or AI-invented numeric observations or unverified numerical findings were used. The recorded Python and browser test executions were performed by Codex and are attributed that way in `ai_provenance_template.csv`; they are not represented here as commands I personally ran.

This is a factual draft based on the workspace and the student's explicit confirmations. The official project PDF requires a Data and AI disclosure statement but does not provide a specific declaration template in the supplied file. If Canvas/course materials prescribe one, transfer and review this content in that format. The student must verify the wording and add their name before submission.

## Rubric and submission status

The current evidence audit is **26 PASS, 1 PARTIAL, 1 NOT VERIFIED, and 2 FAIL**. #14 reflects the student's confirmation of the classroom explanation; #18 remains PASS; #21 remains PARTIAL by the student's decision. #28 is NOT VERIFIED pending the teaching team's decision on an individual submission under the 4–5 person group requirement. #19 (public deployment) and #27 (assessed Git commit/tag) remain FAIL because they have not been completed.

This is a local development project. It has not been publicly deployed, pushed to GitHub, or given an assessed commit/tag. See [rubric_checklist.md](rubric_checklist.md) for criterion evidence and [stage4c_individual_submission_readiness.md](stage4c_individual_submission_readiness.md) for unresolved course and submission decisions.
