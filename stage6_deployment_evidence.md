# Stage 6.1 — Final Deployment Evidence

**Documentation date:** 2026-11-29  
**Actual deployment date:** Not recorded; the student did not provide a deployment date.

## 1. Project Information

|Field|Value|Evidence status|
|---|---|---|
|Project title|Europe's AI Adoption Divide|Verified in README and application title.|
|Research question|From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?|Matches README and app; unchanged.|
|GitHub repository|[https://github.com/murphyfb/eu-ai-adoption-divide](https://github.com/murphyfb/eu-ai-adoption-divide)|Matches the supplied repository and local `origin` URL. Anonymous public accessibility remains unverified.|
|Streamlit public dashboard|[https://eu-ai-adoption-divide-jpn6dhsgpjs8inmemdgcre.streamlit.app/](https://eu-ai-adoption-divide-jpn6dhsgpjs8inmemdgcre.streamlit.app/)|URL supplied by the student; the student reports opening the public page and checking the displayed charts.|
|Deployment platform|Streamlit Community Cloud|Student-reported; Cloud settings were not accessible from this workspace.|
|Deployment date|Not recorded|No date was supplied; this report does not infer a date from the commit or tag timestamp.|

## 2. Deployment Configuration

|Setting|Value|Verification|
|---|---|---|
|GitHub owner|`murphyfb`|Supplied repository URL and local `origin` remote.|
|Repository|`eu-ai-adoption-divide`|Supplied repository URL and local `origin` remote.|
|GitHub repository URL|https://github.com/murphyfb/eu-ai-adoption-divide|Local remote: `https://github.com/murphyfb/eu-ai-adoption-divide.git`.|
|Branch|`main`|Verified as checked-out branch and tracking `origin/main`; the Cloud-selected branch is student-reported, not independently inspected.|
|Entry file|`app.py`|Verified at repository root; the Cloud-configured entrypoint is student-reported, not independently inspected.|
|Python version|3.11|Student-reported deployment setting; the Cloud runtime was not independently inspected. No checked-in `.python-version`, `runtime.txt` or deployment config pins it.|
|Platform|Streamlit Community Cloud|Student-reported; deployment settings/logs were not accessible locally.|
|Public URL|https://eu-ai-adoption-divide-jpn6dhsgpjs8inmemdgcre.streamlit.app/|Supplied by the student and now recorded in README.|

## 3. Git Version Information

The following commands were run in the project directory:

```text
git status --short --branch
## main...origin/main
 M README.md
?? stage6_deployment_evidence.md

git branch --show-current
main

git rev-parse HEAD
df0c9eda702c96b0c5884fc5b41dcf7d2480f9b3

git rev-parse assignment3-final
175f354ff0306db1a5e5109170e207e3dc59548f

git rev-parse assignment3-final^{commit}
df0c9eda702c96b0c5884fc5b41dcf7d2480f9b3

git show --no-patch --format="%H%n%P%n%an%n%ad%n%s" assignment3-final
df0c9eda702c96b0c5884fc5b41dcf7d2480f9b3

murphyfb
Sat Nov 28 22:52:40 2026 +0800
Initial project submission: EU AI adoption dashboard

git remote get-url origin
https://github.com/murphyfb/eu-ai-adoption-divide.git
```

`assignment3-final` is an annotated tag. Its tag-object hash is `175f354ff0306db1a5e5109170e207e3dc59548f`; peeling it with `^{commit}` gives the target commit `df0c9eda702c96b0c5884fc5b41dcf7d2480f9b3`.

The local `main` commit, `origin/main` tracking ref and tag target are the same commit; no newer commit appears in the checked local refs. The tag target's commit subject is **“Initial project submission: EU AI adoption dashboard.”** The current README/report edits are uncommitted and therefore are not included in that tag. No commit, tag operation or push was performed in this stage. The Cloud deployment's exact running revision was not independently checked, so the tag cannot be asserted to match the deployed source solely from this local comparison.

## 4. Manual Deployment Verification

The following facts are based on the student's explicit confirmation:

- The application was successfully deployed to Streamlit Community Cloud.
- The student accessed the public dashboard in a browser at [the supplied public URL](https://eu-ai-adoption-divide-jpn6dhsgpjs8inmemdgcre.streamlit.app/).
- The student confirmed that the webpage rendered normally.
- The student manually checked the dashboard and confirmed that its displayed charts appeared normal.

No claim is made that every filter was tested in the public environment, that all browsers or mobile devices were tested, or that the public page loads within five seconds. No public response-time measurement was supplied.

## 5. Dashboard Components

1. **AI Adoption Trend** — compares Small, Medium and Large enterprise adoption rates across the actual 2021, 2023, 2024 and 2025 survey waves; geography can switch between EU27 and an individual country.
2. **Enterprise Size Comparison** — compares adoption percentages for the three enterprise-size groups across selected countries for one survey year.
3. **Adoption Gap Ranking** — ranks country-level Large-minus-Small adoption differences in percentage points, showing positive/negative direction around zero and time-series break markers.
4. **Country Adoption Heatmap** — scans country-by-wave adoption rates for a selected enterprise-size group, with direct cell values and a supporting table.

## 6. Deployment Evidence Checklist

|Check|Status|Evidence / note|
|---|---|---|
|Public URL recorded|**PASS — student-supplied**|The supplied URL is in README and this report; the student confirms manually opening it.|
|GitHub repository URL recorded|**PASS — local/configuration match**|README, report and local `origin` remote agree.|
|Public repository accessible|**PENDING VERIFICATION**|Anonymous public access was not independently checked in this stage.|
|Deployment branch verified|**PENDING VERIFICATION**|Local branch is `main`; Cloud branch `main` is student-reported but Cloud settings were not inspected.|
|Entry file verified|**PENDING VERIFICATION**|Root `app.py` exists; Cloud entrypoint is student-reported but Cloud settings were not inspected.|
|Python runtime verified|**PENDING VERIFICATION**|Python 3.11 is student-reported; actual Cloud runtime was not inspected.|
|Four charts manually checked|**PASS — student-confirmed**|The student reports manually checking the dashboard and seeing its charts render normally.|
|Interactive filters checked|**PENDING VERIFICATION**|No evidence confirms all filters were manually tested on the public app; Stage 4B has prior local browser interaction evidence.|
|Public loading time measured|**PENDING VERIFICATION**|No public response-time result was supplied; the five-second requirement remains unverified.|
|Final Git commit verified|**PASS — local**|`git rev-parse HEAD` returned `df0c9eda702c96b0c5884fc5b41dcf7d2480f9b3`.|
|Final Git tag verified|**PASS — local**|`assignment3-final` exists and peels to `df0c9eda702c96b0c5884fc5b41dcf7d2480f9b3`.|
|Tag matches current `main` commit|**PASS — local refs**|`HEAD` and the peeled tag target match; the new Stage 6.1 docs remain uncommitted.|
|Tag matches deployed source version|**PENDING VERIFICATION**|The Cloud deployment's exact source revision was not inspected.|

## 7. Limitations and Outstanding Items

- **Rubric #21 remains PARTIAL** based on the Stage 4B interaction timings. No further optimization is claimed or performed.
- **Public loading-time compliance remains unverified** until the public URL is measured; no five-second result is claimed.
- **The actual deployed commit remains unverified.** Local `main` and `assignment3-final` point to the same commit, but the Streamlit Cloud source revision was not checked.
- **Anonymous access to the GitHub repository remains unverified** in this stage, although the local remote URL matches the supplied repository.
- **Cloud configuration details remain partly student-reported:** deployment branch `main`, entry file `app.py`, and Python 3.11 were not independently read from Cloud settings.
- **The actual deployment date was not supplied** and is recorded as not available.
- **Personal provenance/AI Disclosure:** individual completion and instructor acceptance of a single-person provenance record were confirmed by the student. The student's name is still absent from the provenance owner fields; check the identity/wording before hand-in if required.
- **Uncommitted documentation:** README and this report are modified/untracked after the existing tag. They are not in `assignment3-final`; a later authorized commit is required if these updates are to be part of the assessed version.
- No app source, analysis code, tests, research question, Eurostat data, Git tag, or Streamlit settings were changed in this stage.

