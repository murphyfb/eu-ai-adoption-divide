# Stage 4A — Final Quality Assurance & Rubric Audit

**Project:** Europe's AI Adoption Divide  
**Audit date:** 2026-11-28  
**Research question:** From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?  
**Scope:** Local QA, official rubric audit, data integrity, browser interaction and documentation. No deployment, GitHub push or commit was made.

> **Stage 4C status note (2026-11-28):** This report is a historical Stage 4A snapshot. At that point the rubric was interpreted for an assigned group and member records had not been supplied. The student has since confirmed that the project was completed independently. The official brief states groups of 4–5; whether individual completion is permitted is not stated and requires the teaching team's ruling. Current #14, #18, #21 and #28 dispositions are in `rubric_checklist.md` and `stage4c_individual_submission_readiness.md`. Historical findings below are retained as Stage 4A evidence, not current action instructions.

## 1. Executive Summary

The project now has a reproducible local Streamlit dashboard with four data-backed charts, working filters, 18 passing automated tests, and a deterministic Eurostat snapshot-to-processed-data pipeline. Audit checks independently reconfirmed 324 country-size-wave observations, 27 countries, four survey waves (2021, 2023, 2024, 2025), three enterprise sizes, and seven source b flags. The original Eurostat JSON snapshot remained unchanged, and regenerated processed-file hashes were stable.

The official PDF contains 30 binary checks. Evidence status is **24 PASS, 1 PARTIAL, 2 NOT VERIFIED, and 3 FAIL**. These are audit states, not grades. Outstanding failures include criteria requiring later deployment, an assessed Git commit/tag, and genuine contributions from every group member. The exact course Visual Vocabulary taxonomy and documented colour-vision simulation also remain unverified.

Stage 4A fixes include a broken gap-sort ordering, heatmap contrast/readability, national trend break annotations, responsive chart sizing, and documentation/provenance updates. The application is not publicly deployed and is not submission-ready until the manual items in section 10 are resolved.

## 2. Official Rubric Audit — 30 Items

The official source is Assignment 3 Part 2_ Final portfolio.pdf (30 checks, principally pages 2 and 4–6). The full criterion-by-criterion wording, evidence locations, reproducible checks and remaining actions are in [rubric_checklist.md](rubric_checklist.md). This report records the audit result for every numbered item:

| # | Official criterion (short form) | Status | Evidence / reproduction pointer |
|---:|---|---|---|
| 1 | README states the question in one sentence | PASS | README.md; checklist #1 |
| 2 | Question appears on app opening screen | PASS | app.py, browser opening screen; #2 |
| 3 | Question is arguable | PASS | README rationale and published trend/gap; #3 |
| 4 | Persona and decision are named | PASS | README; #4 |
| 5 | Three correctly formed user stories | PASS | README; #5 |
| 6 | Stories can be completed in the app | PASS | app.py, src/ui_components.py; browser routes; #6 |
| 7 | Displayed numbers trace to the data package | PASS | chart inputs/transformations and tests; #7 |
| 8 | App states an answer in text | PASS | opening finding in app.py; #8 |
| 9 | App explains what data cannot show | PASS | methodology/limitations; #9 |
| 10 | Units, baselines and time coverage are clear | PASS | chart axes and methodology; #10 |
| 11 | Claims stay within evidence | PASS | descriptive language, break note and limits; #11 |
| 12 | Every chart has a clear title/caption | PASS | src/charts.py; #12 |
| 13 | At least four charts | PASS | four Plotly chart paths; #13 |
| 14 | At least three Visual Vocabulary families | NOT VERIFIED | Course taxonomy is not in the provided official PDF; #14 |
| 15 | Chart forms suit analytical tasks | PASS | four distinct chart tasks; #15 |
| 16 | Axes/legends include labels and units | PASS | chart definitions; #16 |
| 17 | Values readable without hover | PASS | direct labels and heatmap table; #17 |
| 18 | Colours pass a colour-vision-deficiency check | NOT VERIFIED | palette intent exists; no documented simulation result; #18 |
| 19 | Deployed URL loads in under five seconds | FAIL | no public deployment; deployment is out of scope for this stage; #19 |
| 20 | Opening presents a true whole-dataset finding | PASS | published EU27 aggregate; #20 |
| 21 | Two interactions change output in about a second | PARTIAL | behavior verified; response was not consistently below one second; #21 |
| 22 | Empty filter gives a helpful message | PASS | clear country selection browser check; #22 |
| 23 | At 1366×768 layout scrolls vertically only | PASS | measured client and document widths both 1366; #23 |
| 24 | Sources and latest refresh visible | PASS | data-source section and metadata; #24 |
| 25 | Repository contains raw samples and app inputs | PASS | data/raw/ and data/processed/; #25 |
| 26 | Data dictionary covers datasets and required metadata | PASS | data_dictionary.md; #26 |
| 27 | Submitted commit/tag resolves and runs | FAIL | workspace has no Git repository or assessed commit/tag; #27 |
| 28 | Provenance contains each member’s verified contribution | FAIL | template still has owner placeholders; no member evidence supplied; #28 |
| 29 | Data and AI disclosure is present | PASS | factual draft in README; group review still required; #29 |
| 30 | Processed files regenerate from source sample | PASS | validation script rerun; unchanged outputs/raw hash; #30 |

**Important:** The PDF’s scoring is binary. PARTIAL and NOT VERIFIED are audit workflow labels; they do not imply partial credit.

## 3. Visual Quality Audit

### Chart 1 — AI Adoption Trend

- Shows the four actual waves 2021, 2023, 2024 and 2025. No 2022 value or interpolation is created.
- Uses consistent Small/Medium/Large colours, a percentage axis, titled chart and direct point labels.
- Geography selection switches between the published EU27 aggregate and one country.
- Country-level b flags pass through the trend transformation and render as †; selecting France showed the flagged 2023 value and explanatory warning in browser.
- **Result:** PASS for requested visual/data behaviors. Formal colour-vision-deficiency simulation remains unverified under rubric #18.

### Chart 2 — Enterprise Size Comparison

- Uses grouped horizontal bars for Small, Medium and Large with consistent palette, percentage labels and country names.
- Year and country multiselect change the actual rows shown; country selection is capped to retain readability.
- Break flags are marked on affected bars. The France 2023 and Sweden 2023 rows are flagged.
- **Result:** PASS. Mobile width was checked for page overflow; the plot is responsive, though country labels and dense groups should be rechecked on the actual submission host/device.

### Chart 3 — Adoption Gap Ranking

- Uses Large minus Small in **percentage points (pp)**, a visible zero baseline and signed direct labels.
- Sort control now changes the actual category order. A browser check of “Smallest gap first” placed Romania, Bulgaria, Croatia, Cyprus and Luxembourg at the top in that order for the selected wave.
- The three country-wave rows with any size-class break are marked. This country-wave aggregate flag is documented in the data dictionary.
- **Result:** PASS after fixing the sort-order defect.

### Chart 4 — Country Adoption Heatmap

- Uses the 27-country × four-wave matrix and the chosen enterprise-size series.
- Scale is fixed from 0 to 80 percent across size selections. Values are printed in cells; the supporting table repeats exact values and status marks.
- The heatmap colour ramp was changed to a light-to-blue range with a horizontal scale, improving label readability at 390×844. The page itself had no horizontal overflow at that viewport.
- **Result:** PASS for stated requirements. Formal CVD simulation remains open; category values and table preserve interpretation beyond colour.

### Visual Vocabulary

The dashboard uses line trend, grouped bar comparison, diverging/ranked bar, and matrix/heatmap forms. The provided PDF requires at least three Visual Vocabulary families but does not supply the course taxonomy. Do not claim a formal family mapping until the course material is checked; see rubric #14.

## 4. Interaction Audit

| Interaction/check | Observed result |
|---|---|
| Year selector | Changing comparison/ranking year changed the plotted dataset/title. |
| Trend geography | Selecting France replaced the EU27 series with country rates and exposed its b note. |
| Country selector | Selecting Denmark changed comparison rows; clearing selection displayed a clear empty-state prompt. |
| Enterprise-size selector | Selecting Large changed heatmap values and title. |
| Ranking order | “Smallest gap first” changed the plotted order after the sort fix. |
| Filter combinations | Year, country and size controls were exercised independently; no invalid data combination was observed. |
| Page refresh | Reload restored the app and default state with all four chart sections. |
| Data loading failure | With UTS_AI_DATA_DIR pointed at a missing directory, browser showed a clear error naming the missing CSV and recovery instruction; no traceback was exposed. |
| Desktop viewport | At 1366×768, document width equalled viewport width (1366 px); vertical page scrolling is expected. |
| Narrow viewport | At 390×844, page width equalled viewport width (390 px); heatmap labels remained visible after the visual fix. The supporting table can scroll internally to show all columns. |

Interactivity is functional, not decorative. Local actions were around 1–1.3 seconds in some checks, so the official “about a second” response criterion is **PARTIAL** pending repeated measurement on the eventual deployment host.

## 5. Data Integrity Audit

Independent checks used the actual processed CSVs and reran the project transformation from the saved raw JSON-stat response.

| Check | Result |
|---|---|
| Core observation table | 324 rows × 13 columns |
| Country coverage | 27 EU countries |
| Survey waves | 2021, 2023, 2024, 2025; no 2022 |
| Size categories | 10-49, 50-249, GE250 (Small, Medium, Large) |
| Counts by year/size | 27 rows per wave-size combination |
| Status flags | 7 b: France 2023 all three size groups; Sweden 2023 all three; Netherlands 2025 Small |
| Missing core values | 0 in the 324-row analysis slice; missing source-cube cells are not treated as zero |
| Duplicate key | 0 for geo + year + size_emp |
| Adoption-rate range | 1.06–79.4 percent; all values within [0, 100] |
| Country gap table | 108 rows; 3 country-wave has_break records; recomputed GE250 − 10-49 difference has max absolute error 0 |
| EU27 aggregate | Processed rates match the published EU27_2020 source rows; not a simple unweighted mean of the 27 countries |
| Snapshot integrity | Raw response SHA-256 remained 5c8d7f499bc36b74cbc2e8598fdff24e5c51087cffd99d0c829d2b12da95f9a7 |
| Regeneration | All four processed artifact hashes were identical before and after regeneration |

On the published EU27 series, the Large–Small gap is 22.29 pp in 2021 and 38.03 pp in 2025, a descriptive increase of 15.74 pp. This is a difference in percentage points, not percent growth, and does not establish a cause.

The EU27 values are selected from Eurostat’s own aggregate geography EU27_2020. No country averaging is performed in the dashboard.

## 6. Code Quality Audit

- Structure separates loading (src/data_loader.py), transformations (src/transformations.py), Plotly forms (src/charts.py) and reusable UI text (src/ui_components.py); app.py orchestrates them.
- App reads the project data package. UTS_AI_DATA_DIR is an optional test/deployment override; there are no machine-specific absolute data paths embedded in normal app logic.
- requirements.txt contains Pandas, Plotly, Streamlit, Requests and pytest. The Streamlit minimum is now 1.54, consistent with the width=stretch API used by this app.
- Stage 4A changed deprecated use_container_width=True arguments to width=stretch.
- Reproduction commands:
  - .venv\Scripts\python.exe -m pytest -q
  - .venv\Scripts\python.exe -m pip check
  - .venv\Scripts\python.exe -m compileall -q app.py src tests
  - .venv\Scripts\python.exe scripts\validate_eurostat.py
- Current environment result: tests passed; dependency check clean; compilation succeeded; data regeneration deterministic. A separate clean virtual environment install was not performed, so fresh-install behavior remains to be confirmed.

## 7. Documentation Audit

- **README:** research question, Persona, three user stories, install/run commands, source/method summary, project links, regeneration, and Data/AI disclosure draft are present.
- **Data Dictionary:** covers raw response, metadata, three processed CSV outputs and validation JSON; records columns, meanings, units, observation grain, coverage, latest observation and transformations. Eurostat reuse policy/source citation is stated; it explicitly avoids inventing an SPDX license. Dataset-specific separate SPDX identifier is not provided by the source and is marked as such.
- **Dashboard design:** narrative order, chart rationale, interaction, palette and limitations documented. The exact course Visual Vocabulary family mapping requires course materials.
- **AI provenance matrix:** records actual Codex scope and failure-capable verification examples. It does not invent people; all group_member_owner cells remain NEEDS GROUP MEMBER OWNER, so rubric #28 fails until group members supply truthful rows.
- **AI disclosure:** README accurately describes Codex’s participation and checks for this work, while clearly labeling it a draft for group review.
- **Historical stale wording:** research_proposal.md was not edited because an earlier project instruction explicitly required preserving its original content. It still reflects the earlier stage’s point-in-time rubric availability. The later data_validation_report.md and Stage 3 report correctly record that the PDF was found and reviewed. Review the proposal for historical consistency before submission if preservation is no longer required.

## 8. Issues Found

1. Gap ranking sort control altered state but did not reorder plot categories.
2. Heatmap cell fills/labels lacked sufficient readability at narrow width.
3. Country trend path did not show the b status alongside the rate.
4. Plot sizing used a deprecated Streamlit argument and produced runtime warnings.
5. Provenance matrix contains no verified member-owned rows.
6. There is no deployed URL or assessed Git commit/tag.
7. Exact Visual Vocabulary taxonomy and formal CVD check are absent.
8. Interaction response time is not consistently demonstrated at about one second.
9. No clean-environment install was run.
10. The dashboard table uses an internally scrollable width on narrow screens.

## 9. Issues Fixed

- Corrected gap chart category ordering so sort selection controls actual rendered order.
- Improved heatmap cell contrast/readability and moved its color scale horizontally; retained direct values and table.
- Propagated country trend status markers and displayed break explanation for flagged trend waves.
- Replaced deprecated chart/table sizing arguments with width=stretch and raised minimum Streamlit version to 1.54.
- Added regression tests for gap order and break-marker behavior.
- Updated README disclosure and provenance with actual Stage 4A work and checks.
- Updated the rubric checklist statuses/evidence and corrected stale validation-report rubric references.
- Preserved the original raw JSON and the project’s existing research question.

## 10. Remaining Manual Tasks

1. A group member should compare the four chart forms against the course’s supplied Visual Vocabulary taxonomy and record the exact official family names.
2. Perform and record a formal colour-vision-deficiency simulation/contrast check using the course or accepted testing procedure.
3. Each actual group member must add their own truthful provenance row, contribution and check evidence. Do not copy Codex’s evidence as a member’s work.
4. The group must review and finalize the AI disclosure using the course instructions and its actual use of AI tools.
5. In a later authorized submission stage, deploy the dashboard, test its public URL and load time, and create/verify the assessed Git commit or tag.
6. Consider reconciling historical rubric-status wording from research_proposal.md only if the team authorizes editing that preserved source document.
7. Run installation and smoke test in a clean environment with the pinned/allowed requirements.
8. Recheck narrow-screen layout and table usability in the final hosting/browser environment.

## 11. Final Test Results

Final rerun after the Stage 4A code changes:

    ..................                                                       [100%]
    18 passed in 1.55s
    No broken requirements found.

Commands were .venv\Scripts\python.exe -m pytest -q and .venv\Scripts\python.exe -m pip check. compileall -q app.py src tests completed with exit code 0 and no output. The data regeneration and browser checks are documented above.

An attempted Streamlit AppTest for the missing-file state hung in this environment and was removed rather than left as a misleading or unreliable test. The same failure behavior was verified directly in the browser against a local app configured with a nonexistent data directory. Existing pytest coverage still includes readable missing-file handling in the data loader.

## 12. Deployment Readiness

**Local development: ready for human review. Public submission: not ready.** The dashboard runs locally and the data/test evidence is reproducible. A public URL, assessed source-control reference, team-completed provenance, and final disclosure are absent. No public deployment, GitHub push or commit was performed in this stage.

## 13. Recommended Next Steps

1. Complete the manual tasks in section 10.
2. Review the local app and this audit report with the group.
3. Confirm whether the preserved research proposal should be reconciled with later rubric discovery.
4. Only after approval of the next stage, deploy and record the public URL and measured load time.
5. Create the final assessed Git commit/tag and verify the app from that exact source state.

