"""Download and validate Eurostat isoc_eb_ai; preserves the API response verbatim."""
from __future__ import annotations

import itertools
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
BASE = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ai"
URL = BASE + "?" + urlencode({"lang": "en", "format": "JSON"})


def unravel_jsonstat(doc: dict) -> pd.DataFrame:
    dims = doc["id"]
    categories = [
        [code for code, _ in sorted(doc["dimension"][d]["category"]["index"].items(), key=lambda pair: pair[1])]
        for d in dims
    ]
    shapes = [len(c) for c in categories]
    cells = list(itertools.product(*(range(n) for n in shapes)))
    values = doc.get("value", {})
    statuses = doc.get("status", {}) or {}

    def flat_index(pos):
        idx = 0
        for p, size in zip(pos, shapes):
            idx = idx * size + p
        return idx

    rows = []
    for pos in cells:
        key = str(flat_index(pos))
        value = values.get(key) if isinstance(values, dict) else values[flat_index(pos)]
        status = statuses.get(key, "") if isinstance(statuses, dict) else (statuses[flat_index(pos)] or "")
        row = {d: categories[i][p] for i, (d, p) in enumerate(zip(dims, pos))}
        row["value"] = value
        row["status"] = status or ""
        rows.append(row)
    return pd.DataFrame(rows)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    raw_path = RAW / "eurostat_isoc_eb_ai.json"
    meta_path = RAW / "eurostat_metadata.json"
    if raw_path.exists():
        # Re-runs analyze the immutable acquired snapshot and never replace it.
        raw_bytes = raw_path.read_bytes()
        doc = json.loads(raw_bytes)
        metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    else:
        response = requests.get(URL, timeout=120, headers={"User-Agent": "36104-assignment-data-validation/1.0"})
        response.raise_for_status()
        raw_bytes = response.content
        raw_path.write_bytes(raw_bytes)
        doc = response.json()
        metadata = {
            "dataset": "isoc_eb_ai",
            "source": "Eurostat Statistics API",
            "source_url": URL,
            "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
            "http_status": response.status_code,
            "content_type": response.headers.get("Content-Type"),
            "raw_file": str(raw_path.relative_to(ROOT)),
            "api_label": doc.get("label"),
            "source_agency": doc.get("source"),
            "last_updated": doc.get("updated"),
            "dimension_ids": doc.get("id", []),
            "dimensions": {},
            "status_codes": doc.get("extension", {}).get("status", {}),
            "raw_response_sha256": __import__("hashlib").sha256(raw_bytes).hexdigest(),
        }
        for dim in doc.get("id", []):
            dim_doc = doc["dimension"][dim]
            meta = dim_doc.get("category", {})
            metadata["dimensions"][dim] = {
                "label": dim_doc.get("label"),
                "codes": meta.get("index", {}),
                "labels": meta.get("label", {}),
            }
        meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

    data = unravel_jsonstat(doc)
    # Keep the analysis file to the stated EU27 question, while preserving the
    # complete API response above. The size codes are actual API codes.
    eu27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()
    core = data[
        data["freq"].eq("A")
        & data["nace_r2"].eq("C10-S951_X_K")
        & data["indic_is"].eq("E_AI_TANY")
        & data["unit"].eq("PC_ENT")
        & data["geo"].isin(eu27)
        & data["size_emp"].isin(["10-49", "50-249", "GE250"])
    ].copy()
    labels = metadata["dimensions"]
    core["country_name"] = core["geo"].map(labels["geo"]["labels"])
    core["enterprise_size_label"] = core["size_emp"].map(labels["size_emp"]["labels"])
    core["indicator_label"] = core["indic_is"].map(labels["indic_is"]["labels"])
    core["unit_label"] = core["unit"].map(labels["unit"]["labels"])
    core = core.rename(columns={"time": "year"})
    processed_path = PROCESSED / "eurostat_ai_adoption.csv"
    core.to_csv(processed_path, index=False, encoding="utf-8-sig")

    wide = core.pivot(index=["geo", "country_name", "year"], columns="size_emp", values="value").reset_index()
    status_wide = core.pivot(index=["geo", "country_name", "year"], columns="size_emp", values="status").reset_index()
    for code, label in [("10-49", "small_status"), ("50-249", "medium_status"), ("GE250", "large_status")]:
        wide[label] = status_wide[code].fillna("")
    wide["has_break"] = wide[["small_status", "medium_status", "large_status"]].apply(
        lambda row: row.astype(str).str.contains("b", regex=False).any(), axis=1
    )
    wide["large_minus_small_pp"] = wide["GE250"] - wide["10-49"]
    gap_records = wide[["geo", "country_name", "year", "10-49", "50-249", "GE250", "small_status", "medium_status", "large_status", "has_break", "large_minus_small_pp"]].sort_values(["year", "large_minus_small_pp"], ascending=[True, False]).to_dict("records")
    eu_agg = data[
        data["freq"].eq("A") & data["nace_r2"].eq("C10-S951_X_K")
        & data["indic_is"].eq("E_AI_TANY") & data["unit"].eq("PC_ENT")
        & data["geo"].eq("EU27_2020") & data["size_emp"].isin(["10-49", "50-249", "GE250", "GE10"])
    ][["time", "size_emp", "value", "status"]].sort_values(["time", "size_emp"])
    eu_trend = eu_agg.pivot(index="time", columns="size_emp", values="value").reset_index().rename(columns={"time": "year"})
    eu_trend["large_minus_small_pp"] = eu_trend["GE250"] - eu_trend["10-49"]
    eu_trend["small_change_pp_from_2021"] = eu_trend["10-49"] - eu_trend.loc[eu_trend["year"].eq("2021"), "10-49"].iloc[0]
    eu_trend["medium_change_pp_from_2021"] = eu_trend["50-249"] - eu_trend.loc[eu_trend["year"].eq("2021"), "50-249"].iloc[0]
    eu_trend["large_change_pp_from_2021"] = eu_trend["GE250"] - eu_trend.loc[eu_trend["year"].eq("2021"), "GE250"].iloc[0]
    eu_trend["gap_change_pp_from_2021"] = eu_trend["large_minus_small_pp"] - eu_trend.loc[eu_trend["year"].eq("2021"), "large_minus_small_pp"].iloc[0]
    eu_trend_path = PROCESSED / "eu27_aggregate_trend.csv"
    eu_trend.to_csv(eu_trend_path, index=False, encoding="utf-8-sig")
    gap_path = PROCESSED / "country_size_gap.csv"
    pd.DataFrame(gap_records).to_csv(gap_path, index=False, encoding="utf-8-sig")

    dimensions = [d for d in doc.get("id", []) if d in data.columns]
    duplicated = int(data.duplicated(dimensions, keep=False).sum())
    summary = {
        "dataset": "isoc_eb_ai",
        "raw_url": URL,
        "raw_file": str(raw_path.relative_to(ROOT)),
        "metadata_file": str(meta_path.relative_to(ROOT)),
        "processed_file": str(processed_path.relative_to(ROOT)),
        "eu27_trend_file": str(eu_trend_path.relative_to(ROOT)),
        "country_gap_file": str(gap_path.relative_to(ROOT)),
        "raw_expanded_rows": int(len(data)),
        "raw_dimension_columns": list(data.columns),
        "analysis_rows": int(len(core)),
        "raw_response_sha256": metadata["raw_response_sha256"],
        "analysis_columns": list(core.columns),
        "dimensions": dimensions,
        "dimension_presence": {k: k in dimensions for k in ["geo", "TIME_PERIOD", "time", "sizeclas", "indic_is", "unit", "freq"]},
        "years": sorted(data["time"].dropna().astype(str).unique().tolist()),
        "geo_codes": sorted(data["geo"].dropna().astype(str).unique().tolist()) if "geo" in data else [],
        "size_dimension": "size_emp",
        "size_codes": sorted(data["size_emp"].dropna().astype(str).unique().tolist()),
        "indicator_codes": sorted(data["indic_is"].dropna().astype(str).unique().tolist()) if "indic_is" in data else [],
        "units": sorted(data["unit"].dropna().astype(str).unique().tolist()) if "unit" in data else [],
        "raw_missing_value_cells": int(data["value"].isna().sum()),
        "analysis_missing_values": int(core["value"].isna().sum()),
        "analysis_flag_counts": core["status"].replace("", "NO_FLAG").value_counts().to_dict(),
        "status_counts": data["status"].value_counts(dropna=False).to_dict(),
        "duplicate_dimension_rows": duplicated,
        "raw_dtypes": {k: str(v) for k, v in data.dtypes.items()},
        "raw_missing_by_column": {k: int(v) for k, v in data.isna().sum().items()},
        "analysis_valid_country_counts_by_year_size": core[core["value"].notna()].groupby(["year", "size_emp"])["geo"].nunique().rename("valid_countries").reset_index().to_dict("records"),
        "analysis_observation_counts_by_year_size": core[core["value"].notna()].groupby(["year", "size_emp"]).size().rename("valid_observations").reset_index().to_dict("records"),
        "eu27_aggregate_adoption_rates": eu_agg.to_dict("records"),
        "eu27_aggregate_trend_and_gaps": eu_trend.to_dict("records"),
        "country_rates_and_gaps": gap_records,
        "research_slice_duplicate_keys": int(core.duplicated(["geo", "year", "size_emp"]).sum()),
    }
    summary_path = PROCESSED / "validation_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
