# Dashboard design — Europe's AI Adoption Divide

## Audience and decision

**Mira — EU Digital Policy Analyst** compares country and firm-size adoption to decide where targeted support might be warranted. The dashboard gives a narrative answer first, then lets her inspect country variation, rankings, survey waves and definitions.

## Narrative sequence

1. **Introduction:** one-sentence research question and audience.
2. **Key finding:** EU27 published aggregate gap, rates by size, and a qualified descriptive answer.
3. **AI Adoption Trend:** EU27 aggregate by default; geography selector switches to a country's own data.
4. **Enterprise Size Comparison:** survey-year selector and country multiselect (maximum eight) keep direct comparison legible.
5. **Adoption Gap Ranking:** survey year and ascending/descending ranking; zero baseline and break marker.
6. **Country Adoption Heatmap:** enterprise-size selector, fixed 0–80% colour scale, visible in-cell values, and a data table.
7. **Methodology and Limitations:** definitions, population, missing 2022, break flags, aggregate caveat and causal limit.
8. **Data Sources:** exact Eurostat API/product links and locally recorded refresh timestamps.

## Chart tasks and visual vocabulary

|Chart|Form|Analytic task (descriptive, not the course family taxonomy)|Why the form fits|Direct reading and status|
|---|---|---|---|---|
|AI Adoption Trend|Multi-series line with point labels|Compare actual survey waves over time|Actual survey waves are ordered time observations; lines show the trajectory without adding 2022.|Every point is labeled as a percentage; enterprise sizes use different line dashes and marker shapes as well as colour.|
|Enterprise Size Comparison|Grouped horizontal bars by country and firm-size band|Compare magnitudes across countries and sizes|The common baseline makes size groups comparable; horizontal labels support country names.|Each bar has a numeric percentage; fills use distinct patterns as well as size colour; `†` marks a break. Country selection is capped at eight.|
|Adoption Gap Ranking|Sorted horizontal bars centered on zero|Rank signed differences|A shared zero baseline makes positive/negative Large−Small pp gaps explicit and reveals extremes.|Every bar has a signed pp label; direction is encoded by sign and zero baseline as well as colour; break-affected gaps carry `†`.|
|Country Adoption Heatmap|Country × survey-wave matrix|Scan a two-way table of rates|Fixed scale supports scanning the country-by-wave pattern for a selected size group.|Every cell is annotated; a table repeats values and `†` denotes break.|

The student confirms that the classroom explanation identifies the chart forms as spanning distinct Visual Vocabulary families. No formal family names are transcribed here, and no written course taxonomy is claimed. This confirmation is recorded for rubric #14 in `rubric_checklist.md` and `stage4c_individual_submission_readiness.md`.

## Interaction design

- Geography selector changes the trend series between the EU27 aggregate and a single country.
- Year selector changes the country size comparison.
- Country multiselect changes the comparison and has an explicit empty-selection message.
- Gap year and ordering control change the ranking and its extremes.
- Firm-size selector changes heatmap values and the accompanying table.
- Each selection operates on data tables in the package; no decorative or simulated controls are used.

## Visual system and layout

- Consistent size colors use a color-vision-friendly palette inspired by Okabe–Ito: Small blue (`#0072B2`), Medium orange (`#E69F00`), Large bluish green (`#009E73`). Category names and labels accompany every color.
- Gap signs use blue for positive and vermilion for negative, with a zero reference line and signed labels.
- Heatmap uses one fixed 0–80% scale for every size selection; cell values remain visible independently of color.
- Wide page layout, compact cards, restrained borders, and vertical narrative flow. Chart height follows country count; no chart requires an unlabelled horizontal page scroll.
- Break-in-series `b` is represented by `†` and a nearby explanation, not color alone.

## Colour-vision simulation audit

The size palette and data-backed diagnostic examples were simulated at severity 1. Protanopia and deuteranopia use Machado, Oliveira & Fernandes (2009); true tritanopia uses the Brettel, Viénot & Mollon (1997) model through DaltonLens-Python 0.1.5. The reproducible audit-only dependency is listed in `audit_requirements.txt`; run `python -m pip install -r audit_requirements.txt` before `python scripts/audit_color_vision.py`. The test plate and machine-readable RGB results are saved under `audit_artifacts/`.

The blue and green size colours approach one another under Brettel tritanopia simulation (pairwise ΔE76 = 11.34 in the palette calculation). To reduce reliance on hue, trend lines pair colour with distinct dash and marker shapes, grouped bars pair colour with fill patterns, gap direction uses signed labels and a zero baseline, and heatmap cells print their values on the fixed sequential scale. All four simulated panels were inspected in `audit_artifacts/cvd_dashboard_diagnostic.png`. This is a visual simulation aid, not a substitute for testing with people with colour-vision deficiency. See `stage4b_readiness_report.md` for methods and limitations.

## Data and answer boundaries

The current file contains 2021, 2023, 2024 and 2025; it does not contain 2022. Small means 10–49, Medium 50–249, Large 250+. AI adoption means enterprises reporting at least one of Eurostat's defined AI technologies, as a percentage of enterprises. It does not measure intensity, productivity impact, or causal mechanisms. The EU27 published aggregate is not the simple mean of the 27 country values.
