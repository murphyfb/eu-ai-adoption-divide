# Stage 4C — Individual Contribution & Final Submission Readiness

**Project:** Europe's AI Adoption Divide  
**Date:** 2026-11-28  
**Research question:** *From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?*  
**Scope:** Individual contribution records, disclosure draft, official group-rule check, rubric update and final submission readiness. No public deployment, GitHub push, assessed commit/tag, or raw data modification was made.

## 1. Executive Summary

The student confirms that this project was completed independently and that there were no other student contributors. The official brief, however, says the assignment groups are **4–5 students**, groups are allocated and final, and one portfolio is submitted per group. The supplied PDF does not state an individual-work exemption. Therefore, this report records the actual solo work without inventing members, but the student must ask the teaching team whether the individual submission is authorized and how the group-specific rubric applies.

Current audit: **26 PASS, 1 PARTIAL, 1 NOT VERIFIED, 2 FAIL**. #14 is PASS based on the student's explicit confirmation of the classroom explanation, without inventing family names or claiming written lecture evidence. #18 remains PASS with the Stage 4B simulation evidence and student's own visual inspection confirmation. #21 remains PARTIAL with unchanged measured values; the student has decided not to optimize further. #28 is NOT VERIFIED pending the group-rule ruling. #19 and #27 remain FAIL until later deployment and assessed source-control reference checks.

**Stage 5 decision:** **Not ready for public deployment/final submission.** Internal final-preparation work may proceed, but the individual-work exception is a course-policy blocker that must be resolved with the teaching team before treating the solo portfolio as compliant. No technical or rubric work was performed to falsely clear deployment-related checks.

## 2. Individual Project and Official Group Requirement

The student explicitly states that they completed the project alone and had no other student contributors. No other student names or contributions have been entered.

The official source [Assignment 3 Part 2_ Final portfolio.pdf](<Assignment 3 Part 2_ Final portfolio.pdf>) says on page 1: “Your group of 4 or 5 is allocated and final”; it also says one submission per group. Page 2 requires an AI provenance matrix and says “Each member owns at least one row.” The PDF does **not** say that individuals may submit alone or waive the group requirement. This is an explicit course requirement, not something this audit can waive. Whether the instructor has separately approved this student's individual completion is **NEEDS TEACHING TEAM CONFIRMATION**.

The same PDF lists the portfolio due date as **20 November 2026 at 23:59**. The current date is **28 November 2026**. Confirm the applicable late-submission, extension or special-consideration instructions with the teaching team as well; this report does not presume an extension.

Suggested question to the teaching team: **“The brief says Assignment 3 groups are allocated groups of 4–5 and one portfolio is submitted per group. I have completed this project individually. Is an individual submission authorized, and does my own provenance row satisfy rubric #28 in this case?”**

## 3. Student's Actual Contributions

The CSV separates student contributions from AI use. It contains three student-contribution entries supported by explicit user confirmations and project evidence:

|Contribution recorded|Evidence basis|Boundary|
|---|---|---|
|Selected/confirmed the research question, Eurostat dataset and scope|Project conversation and current project README/app/data metadata|The student owns research and scope decisions; this does not imply they authored the data scripts.|
|Set project constraints and accepted current interaction performance without further optimization|Stage 4C decision plus measured results preserved in Stage 4B report|No performance improvement is claimed; #21 stays PARTIAL.|
|Confirmed the classroom Visual Vocabulary explanation and personally inspected the normal/CVD views|Explicit student confirmation in Stage 4C; matching project chart forms and saved diagnostic image|No family names, lecture notes or written course proof are invented.|

The student's name is not present in the workspace, so it is left as **NAME NEEDS STUDENT ENTRY**. The student should correct or add any personal activities not represented here before submission. The current evidence does not establish that the student personally wrote the Python code or ran pytest/benchmark/data-generation commands; those executions are attributed to Codex.

## 4. Codex's Actual Assistance

The CSV records seven substantive AI-use entries, with **OpenAI Codex** identified as the tool and the individual student identified as the requesting/owning student (name pending). The output is clearly attributed to Codex rather than to the student:

- Research/source investigation and preparation of `research_proposal.md`.
- Eurostat download/parsing/validation code and data outputs.
- Streamlit application, transformations, Plotly charts and interaction code.
- Automated test authoring and execution (latest recorded run: 19 passed in a fresh Python 3.11 environment).
- Documentation and Stage 4A official rubric/code/data audit.
- Stage 4B CVD simulation, browser interaction timings, compute benchmark, fresh environment and regression validation.
- This Stage 4C evidence review, rubric update and disclosure/provenance documentation.

The provenance checks name failure conditions, such as a changed raw hash, duplicate observation key, invalid percentage, incorrect gap, failed regression assertion, unchanged chart after a control change, malformed CSV, or an incorrect interpretation of the official group rule. Evidence paths are included per row in `ai_provenance_template.csv`.

## 5. AI Provenance Matrix Update

`ai_provenance_template.csv` now has the official provenance fields (`artefact`, `who`, `tool`, request, output, failure-capable verification and outcome), plus `record_type`, evidence path and owner-status columns. It records:

- **3 Student contribution** rows, explicitly marked as human decisions/reviews and not AI-generated work.
- **7 AI use** rows, with Codex's role and validations identified.

No fictional team member or contribution is present. Add the student's name in the `who` and `owner_status` values before final submission. The CSV keeps test execution attributed to Codex and distinguishes the student's own visual inspection/decisions from those machine checks.

## 6. Individual Data and AI Disclosure Draft

The README contains this personal disclosure draft for student review:

> I completed this project independently. I selected and confirmed the research direction, question, dataset and analysis scope; I set the project requirements and decisions. I also confirm that I reviewed the normal and three colour-vision simulation views and judged the enterprise-size categories distinguishable, and that I chose to accept the measured interaction performance without further optimization. My name and any additional personal work not evidenced in the project record must be added or corrected by me before submission.
>
> OpenAI Codex assisted with source investigation; Eurostat acquisition, data processing and validation scripts; Streamlit, Pandas and Plotly implementation; automated tests; project documentation; and Stage 4A/4B/4C quality reviews, including CVD simulation and interaction measurement. I did not write Codex-generated code myself. The figures and reported statistics are calculated from the saved Eurostat source data using the documented transformations. No synthetic or AI-invented numeric observations or unverified numerical findings were used. The recorded Python and browser test executions were performed by Codex and are attributed that way in `ai_provenance_template.csv`; they are not represented here as commands I personally ran.

The official PDF requires a Data and AI disclosure statement but gives no declaration template in the supplied document. If the course site supplies a separate template or wording rule, this draft must be transferred/reviewed against it. The student's name and final approval are still needed. No other AI tools are claimed.

## 7. README and Other Documentation Changes

- `README.md`: states the individual-project claim, but also discloses the official group requirement and need for instructor confirmation; retains question/persona/stories, data/methods, run instructions, test and regeneration commands; replaces group-review language with an individual disclosure draft.
- `ai_provenance_template.csv`: separates three human contribution records from seven Codex use records and supplies verifiable evidence references; no other people are fabricated.
- `rubric_checklist.md`: updates #14 to PASS based on student confirmation, keeps #18 PASS and #21 PARTIAL, changes #28 to NOT VERIFIED, and updates the tally.
- `dashboard_design.md`: records the student's classroom confirmation without inventing formal family names.
- `stage4a_final_audit_report.md` and `stage4b_readiness_report.md`: retain their dated historical audit content and add a Stage 4C status note so old group assumptions/action items are not mistaken for current decisions.
- `research_proposal.md`, the Eurostat raw JSON, processed data, application code and chart design were not substantively changed in this stage.

## 8. Official Rubric Status — 30 Items

|#|Status|#|Status|#|Status|
|---:|---|---:|---|---:|---|
|1|PASS|11|PASS|21|PARTIAL|
|2|PASS|12|PASS|22|PASS|
|3|PASS|13|PASS|23|PASS|
|4|PASS|14|PASS¹|24|PASS|
|5|PASS|15|PASS|25|PASS|
|6|PASS|16|PASS|26|PASS|
|7|PASS|17|PASS|27|FAIL|
|8|PASS|18|PASS²|28|NOT VERIFIED³|
|9|PASS|19|FAIL|29|PASS⁴|
|10|PASS|20|PASS|30|PASS|

1. #14 relies on the student's direct confirmation of classroom teaching; it does not name formal families or claim written course evidence.
2. #18 remains PASS from Stage 4B's reproducible simulations and the student's own confirmation of visual inspection.
3. #28 is not verified because the documented course rule requires an assigned 4–5 person group and does not document an individual exception.
4. #29 has a factually scoped individual disclosure draft; the student still must verify the final course-specific format and own the submitted statement.

## 9. Items the Student Must Confirm

1. Add the student's real name to README/provenance and confirm the three human-contribution records describe their own work accurately.
2. Ask the teaching team whether an individual submission is permitted under the stated 4–5 student group requirement and what that means for rubric #28 and the “one submission per group” rule.
3. Check whether Canvas/course materials provide a specific AI declaration template; review/adapt the README draft accordingly.
4. Personally approve the final Data and AI disclosure and any additional personal contribution details. Do not imply personal code authorship or personal execution of Codex-run tests.

## 10. Matters for the Teaching Team

- Is a single-student submission authorized despite the official 4–5 member group assignment and one-portfolio-per-group rule?
- For an authorized individual submission, is one student-owned AI provenance record sufficient for rubric #28, or is there an alternate process?
- Is there a separate declaration form or required wording beyond the statement specified in the supplied PDF?
- Given the listed 20 November deadline, what submission or late/extension process applies now?

No group size exception or grading waiver is inferred in this report.

## 11. Stage 5 / Final Deployment Readiness

**Decision: NO-GO for public deployment and final submission until the teaching team confirms the individual-work exception.** The rubric also still records #19 FAIL (no deployed URL under five seconds) and #27 FAIL (no assessed commit/tag). These require later authorized actions and evidence. #21 stays PARTIAL by the student's choice, with the Stage 4B measured timing retained; no additional optimization was performed.

After course approval, technical deployment preparation can proceed without reopening the research question, changing the dataset, redesigning charts, modifying the palette, or optimizing the interactions. Deployment, GitHub push and assessed commit/tag were not done in Stage 4C.

## 12. Stage 4C Validation Scope

The Stage 4C CSV was parsed with Python: **10 records** were read successfully (3 student contribution records and 7 AI-use records), all required provenance fields were non-empty, and all rows use the single pending student owner label. Markdown status counts and cross-document wording were checked. No pytest run was requested or performed in this documentation-only stage; the latest 19-test result is the Stage 4B fresh-environment evidence summarized above. No source code, app logic, tests, raw data or processed data were changed.

