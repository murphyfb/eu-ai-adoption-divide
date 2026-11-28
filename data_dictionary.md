# Data dictionary

All local data derives from Eurostat dataset `isoc_eb_ai`, DOI `10.2908/isoc_eb_ai`. API: <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ai?lang=en&format=JSON>. Dataset page: <https://ec.europa.eu/eurostat/web/products-datasets/-/isoc_eb_ai>. Reuse notice: <https://ec.europa.eu/eurostat/help/copyright-notice>. Eurostat's current reuse notice authorises commercial and non-commercial reuse of statistical data, metadata and publications with source acknowledgement, subject to specified exceptions; it does not assign this dataset a separate SPDX identifier. Cite `Eurostat, isoc_eb_ai, DOI 10.2908/isoc_eb_ai`, the access/refresh date, and identify changes. Check the notice again if the reuse context changes.

## Source snapshot: `data/raw/eurostat_isoc_eb_ai.json`

|Property|Definition|
|---|---|
|Format / publisher|Eurostat Statistics API JSON-stat 2.0|
|Time coverage|Snapshot includes 2021, 2023, 2024 and 2025; latest observation 2025|
|Raw dimensions|`freq`, `size_emp`, `nace_r2`, `indic_is`, `unit`, `geo`, `time`; each combination is an observation coordinate|
|Value / status|`value` is the percentage measure; `status` is an observation attribute expanded by the validation script|
|Observation key|The API does not declare a database primary key. The seven dimension codes form the observation grain; this composite was checked for duplicates after expansion.|
|Transformation|No edits to this source file. `scripts/validate_eurostat.py` reads it as an immutable snapshot and writes processed outputs.|
|Refresh/hash|Recorded in `data/raw/eurostat_metadata.json`; SHA-256 in that metadata and `validation_summary.json`.|

## Metadata: `data/raw/eurostat_metadata.json`

Machine-readable API labels, category code/label dictionaries, status meanings, URL, UTC download time, API update time, response status and SHA-256. It is descriptive metadata rather than an additional observation dataset. Its keys are `dataset`, `source`, `source_url`, `downloaded_at_utc`, `http_status`, `content_type`, `raw_file`, `api_label`, `source_agency`, `last_updated`, `dimension_ids`, `dimensions`, `status_codes`, and `raw_response_sha256`; the nested `dimensions` object maps each dimension ID to its label, category codes and category labels. It has no observation grain or primary key. Units and time coverage inherit from the source dataset description above.

## Processed files

### `data/processed/eurostat_ai_adoption.csv`

- **Rows/key:** 324 observations; unique analysis grain `geo + year + size_emp` after fixing frequency, NACE, AI indicator, unit and EU27 country set.
- **Coverage/latest:** EU27 countries × 2021, 2023, 2024, 2025 × Small/Medium/Large; latest 2025.
- **Filter:** `freq=A`; `nace_r2=C10-S951_X_K`; `indic_is=E_AI_TANY`; `unit=PC_ENT`; 27 EU member codes; `size_emp` in `10-49`, `50-249`, `GE250`.
- **Missing/status:** No missing `value` in the 324-row analysis slice. The original `status` is preserved; blank means no status flag, `b` means break in time series. Do not treat missing values elsewhere in the full source cube as zero.

|Column|Meaning|Unit / type|
|---|---|---|
|`freq`|Time frequency (`A`)|Category code|
|`size_emp`|Persons-employed size group|Category code|
|`nace_r2`|NACE Rev.2 activity coverage|Category code|
|`indic_is`|Information-society indicator (`E_AI_TANY`)|Category code|
|`unit`|Measure (`PC_ENT`)|Category code; percentage of enterprises|
|`geo`|Eurostat reporting geography|Country code|
|`year`|Source `time` dimension|Year string|
|`value`|Enterprises using at least one defined AI technology|Percent, 0–100|
|`status`|Eurostat observation status|Flag string; blank or `b` for the selected cases|
|`country_name`|Official geography label|Text|
|`enterprise_size_label`|Official size-group label|Text|
|`indicator_label`|Official indicator definition|Text|
|`unit_label`|Official unit definition|Text|

### `data/processed/eu27_aggregate_trend.csv`

- **Rows/key:** 4; unique `year`.
- **Coverage/latest:** Eurostat published EU27 aggregate, 2021/2023/2024/2025; latest 2025.
- **Source/units:** same source and filters, `geo=EU27_2020`; percentage columns are percentages of enterprises; derived difference columns are percentage points.
- **Transform:** select four mutually exclusive published size classes plus `GE10`; calculate `large_minus_small_pp = GE250 − 10-49`; compute each size's percentage-point change from 2021. No interpolation. EU27 is not computed as a simple average of country values.

|Column|Meaning|Unit|
|---|---|---|
|`year`|Survey wave|Year|
|`10-49`|Small adoption rate|Percent|
|`50-249`|Medium adoption rate|Percent|
|`GE250`|Large adoption rate|Percent|
|`GE10`|All covered enterprises with 10+ employed persons|Percent; source aggregate|
|`large_minus_small_pp`|Large minus Small|Percentage points|
|`small_change_pp_from_2021`|Small rate minus its 2021 rate|Percentage points|
|`medium_change_pp_from_2021`|Medium rate minus its 2021 rate|Percentage points|
|`large_change_pp_from_2021`|Large rate minus its 2021 rate|Percentage points|
|`gap_change_pp_from_2021`|Current gap minus 2021 gap|Percentage points|

### `data/processed/country_size_gap.csv`

- **Rows/key:** 108; unique `geo + year` (27 countries × 4 waves); latest year 2025.
- **Fields:** `geo`, `country_name`, `year`; `10-49`, `50-249`, `GE250` are AI adoption percentages; `small_status`, `medium_status`, `large_status` retain each source status; `has_break` is true when any of the three comparison rates has a `b`; `large_minus_small_pp` is `GE250 − 10-49` in percentage points.
- **Primary key:** not asserted by Eurostat; observed grain `geo + year` is unique in this derived table.
- **Transform:** pivot the 324-row adoption table to one country/year row; copy source status by size; calculate break marker from source flags; calculate gap from the exact rate fields. No zero imputation or interpolation.

### `data/processed/validation_summary.json`

Machine-readable validation output from the same source snapshot; it is a validation product, not an independent statistical source. Keys and meanings: `dataset` (source dataset code); `raw_url`, `raw_file`, `metadata_file`, `processed_file`, `eu27_trend_file`, `country_gap_file` (source/artefact references); `raw_expanded_rows`, `analysis_rows` (record counts); `raw_dimension_columns`, `analysis_columns`, `dimensions`, `dimension_presence`, `years`, `geo_codes`, `size_dimension`, `size_codes`, `indicator_codes`, `units` (schema and coverage); `raw_response_sha256` (integrity hash); `raw_missing_value_cells`, `analysis_missing_values`, `analysis_flag_counts`, `status_counts`, `duplicate_dimension_rows`, `raw_dtypes`, `raw_missing_by_column`, `research_slice_duplicate_keys` (quality checks); `analysis_valid_country_counts_by_year_size`, `analysis_observation_counts_by_year_size` (coverage counts); `eu27_aggregate_adoption_rates`, `eu27_aggregate_trend_and_gaps`, `country_rates_and_gaps` (source values and derived results). Counts are records/cells; adoption values are percent; gap/change values are percentage points; code arrays are categorical identifiers. The JSON has no row-level observation key; nested results are indexed by their included geography/year/size fields. Transform: the summary-building block in `scripts/validate_eurostat.py`.

## Dataset-level provenance shared by local outputs

The raw response, metadata, three processed CSVs and validation summary all derive from the same Eurostat API dataset and are stored in the `data/` package. Source and reuse terms are described at the top of this dictionary. Raw/latest source observation year is 2025; the API's last update timestamp and local snapshot time are recorded in `data/raw/eurostat_metadata.json`. All processed-file transforms are listed above. Local derived files do not create a new upstream licence; retain source attribution and the original observation status flags.

## Definitions and scope

- `E_AI_TANY`: enterprises using at least one of the listed AI technologies.
- `PC_ENT`: percentage of enterprises.
- `Small=10–49`, `Medium=50–249`, `Large=250+` persons employed. The survey population starts at 10; micro-enterprises below 10 are not represented in these comparisons.
- Available survey waves are not annual-complete. 2022 is absent; no interpolation is used.
- Eurostat status `b` means break in time series. Original status is retained and visualized with `†`.
