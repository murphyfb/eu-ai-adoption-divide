# Stage 3 Development Report

**Project:** Europe's AI Adoption Divide  
**Research question:** From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?  
**Status:** Initial local Streamlit implementation ready for human review. This is not final acceptance, deployment, or submission.

## 1. Summary

The initial narrative dashboard and supporting Python modules were implemented using the project’s processed Eurostat data. The official Assignment 3 PDF was available and reviewed; its 30 portfolio criteria are captured in `rubric_checklist.md`. The earlier report discrepancy was resolved: `eurostat_ai_adoption.csv` contains 13 columns, not 14. The country gap table now carries the source status for each size group and a `has_break` flag. The original Eurostat JSON snapshot was left untouched.

The dashboard includes the four requested visualisations, working year/geography/country/size/order controls, explanatory notes, and source information. The local browser smoke check loaded all four charts at 1366×768 with no horizontal overflow or browser console errors. The suite reports **16 passed**.

## 2. Rubric and alignment

The official PDF’s 30 criteria were extracted into `rubric_checklist.md` and mapped to the current deliverables. The rubric emphasizes question/persona/stories, analytical quality, visual form, application behaviour, and data package/process. The application presents the selected research question and Mira persona and the README records three user stories. The checklist marks evidence and remaining work rather than claiming final compliance.

The PDF itself does not specify a complete “Visual Vocabulary families” taxonomy. The design document therefore describes chart forms and analytic tasks without inventing course terminology. Group member provenance and final AI disclosure entries require the team to complete the template with actual member contributions.

## 3. Data QA corrections

- Corrected `data_validation_report.md`: the processed adoption table is **324 rows × 13 columns**; the previous 14-column statement was inaccurate.
- `country_size_gap.csv` now has 108 rows and carries `small_status`, `medium_status`, and `large_status`, plus `has_break`.
- The flagged country/wave breaks are France 2023, Sweden 2023, and Netherlands 2025. Status `b` is retained and treated as a break marker, not a numeric value.
- Reviewed the JSON-stat parser’s category ordering; categories are ordered by their explicit category index before reshape.
- `scripts/validate_eurostat.py` reads the saved raw JSON snapshot for repeatable validation and does not replace it. The raw snapshot was not modified in this stage.
- Revalidated duplicate keys, rate bounds, and large-minus-small calculation through the test suite.

## 4. Implemented application

Files include `app.py`, `src/data_loader.py`, `src/transformations.py`, `src/charts.py`, and `src/ui_components.py`.

- **AI Adoption Trend:** EU27 or one selected country, with actual survey waves only (2021, 2023, 2024, 2025); no 2022 interpolation.
- **Enterprise Size Comparison:** one survey year and up to eight selected countries, three firm-size groups, and break symbols. Empty selection produces an explanatory message.
- **Adoption Gap Ranking:** year selector, largest/smallest-first order control, positive/negative percentage-point gap, and break notice.
- **Country Adoption Heatmap:** 27 EU countries across available waves, size selector, fixed 0–80% scale, and an accessible data table.
- Methodology and source sections explain size definitions, the meaning of `b`, and limits of adoption-rate interpretation. EU27 published aggregate is explicitly distinguished from the unweighted mean of 27 countries.

Enterprise groups are Small = 10–49 persons employed, Medium = 50–249, and Large = 250+. Adoption is the reported share of enterprises using at least one covered AI technology; it is not usage intensity. Descriptive changes are not causal effects.

## 5. Verification performed

### Automated tests

Command: `.venv\\Scripts\\python.exe -m pytest -q`  
Result: **16 passed in 2.52s** on the final run.

Tests cover loading and expected columns, unique keys, rate limits, gap arithmetic, year/country filters, empty selections, break status propagation, and chart input data consistency.

### Streamlit and browser smoke check

The app was launched locally on `http://127.0.0.1:8501/`. Browser inspection confirmed the title, narrative, KPIs, four chart panels, and filters rendered. At a 1366×768 viewport, page width equalled viewport width (no horizontal overflow); vertical scrolling is expected for the long narrative page. Interactions checked: year changed to 2023, clearing country selection surfaced a helpful empty-state message, selecting Medium changed the heatmap size control, and selecting “Smallest gap first” updated the radio state. Browser console logs were empty.

This was a local smoke check, not full accessibility, cross-browser, or final acceptance testing. No public deployment or GitHub push was performed.

## 6. Known limits and remaining review

- Eurostat survey waves are 2021, 2023, 2024, and 2025; year-to-year continuity cannot be inferred, and 2022 is absent.
- Break flags for FR 2023, SE 2023, and NL 2025 warrant caution in cross-wave interpretation.
- Rates describe enterprise prevalence, not intensity, quality, productivity, or causal impact.
- National and EU aggregates may reflect differences in survey sampling and aggregation; the EU27 aggregate is the published series.
- Browser checking was performed in one local desktop viewport only.
- The rubric checklist, data dictionary, README, and provenance template should be reviewed by the team. Replace `NEEDS GROUP MEMBER OWNER` entries with real names/contributions; do not claim unverified individual work.
- Confirm course-specific AI disclosure wording with the group and include all actual uses. The project currently records this as draft provenance, not a fabricated final declaration.

## 7. Deliverables

- Application: `app.py` and `src/`
- Dependencies: `requirements.txt`
- Tests: `tests/`
- QA / field reference: `data_validation_report.md`, `data_dictionary.md`
- Design and rubric mapping: `dashboard_design.md`, `rubric_checklist.md`
- Team disclosure support: `README.md`, `ai_provenance_template.csv`
- Reproducible validation entry point: `scripts/validate_eurostat.py`

**Handoff:** ready for human review of narrative interpretation, rubric checklist, team provenance, and local dashboard behaviour. Do not treat this report as final submission approval.
