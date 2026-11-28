"""Load and validate the versioned Eurostat analysis files."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
PROCESSED_DIR = DATA_DIR / "processed"
RAW_DIR = DATA_DIR / "raw"

ADOPTION_COLUMNS = {
    "freq", "size_emp", "nace_r2", "indic_is", "unit", "geo", "year",
    "value", "status", "country_name", "enterprise_size_label",
    "indicator_label", "unit_label",
}
GAP_COLUMNS = {
    "geo", "country_name", "year", "10-49", "50-249", "GE250",
    "small_status", "medium_status", "large_status", "has_break",
    "large_minus_small_pp",
}
TREND_COLUMNS = {"year", "10-49", "50-249", "GE250", "large_minus_small_pp"}


def _read_csv(path: Path, required: set[str]) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Required data file not found: {path}")
    try:
        frame = pd.read_csv(path, dtype={"status": "string", "small_status": "string", "medium_status": "string", "large_status": "string"})
    except (pd.errors.ParserError, UnicodeDecodeError, OSError) as exc:
        raise ValueError(f"Could not read data file {path}: {exc}") from exc
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Data file {path} is missing required columns: {sorted(missing)}")
    return frame


def load_adoption_data(data_dir: Path | str = DATA_DIR) -> pd.DataFrame:
    data_dir = Path(data_dir)
    frame = _read_csv(data_dir / "processed" / "eurostat_ai_adoption.csv", ADOPTION_COLUMNS)
    frame["year"] = frame["year"].astype(str)
    frame["value"] = pd.to_numeric(frame["value"], errors="coerce")
    frame["status"] = frame["status"].fillna("")
    if frame["value"].isna().any():
        raise ValueError("Adoption CSV contains empty or non-numeric values in the selected analysis slice.")
    if not frame["value"].between(0, 100).all():
        raise ValueError("Adoption rates must be between 0 and 100 percent.")
    if frame.duplicated(["geo", "year", "size_emp"]).any():
        raise ValueError("Adoption CSV has duplicate geo/year/size_emp keys.")
    return frame


def load_gap_data(data_dir: Path | str = DATA_DIR) -> pd.DataFrame:
    data_dir = Path(data_dir)
    frame = _read_csv(data_dir / "processed" / "country_size_gap.csv", GAP_COLUMNS)
    frame["year"] = frame["year"].astype(str)
    for col in ["10-49", "50-249", "GE250", "large_minus_small_pp"]:
        frame[col] = pd.to_numeric(frame[col], errors="coerce")
    frame["has_break"] = frame["has_break"].astype(str).str.lower().map({"true": True, "false": False})
    if frame["has_break"].isna().any():
        raise ValueError("Gap data has invalid has_break values; expected True/False.")
    if frame[["10-49", "50-249", "GE250", "large_minus_small_pp"]].isna().any().any():
        raise ValueError("Gap data contains missing numeric values.")
    if not frame["large_minus_small_pp"].between(-100, 100).all():
        raise ValueError("Gap values must be between -100 and 100 percentage points.")
    if frame.duplicated(["geo", "year"]).any():
        raise ValueError("Gap CSV has duplicate geo/year keys.")
    for col in ["small_status", "medium_status", "large_status"]:
        frame[col] = frame[col].fillna("")
    return frame


def load_trend_data(data_dir: Path | str = DATA_DIR) -> pd.DataFrame:
    data_dir = Path(data_dir)
    frame = _read_csv(data_dir / "processed" / "eu27_aggregate_trend.csv", TREND_COLUMNS)
    frame["year"] = frame["year"].astype(str)
    for col in ["10-49", "50-249", "GE250", "large_minus_small_pp"]:
        frame[col] = pd.to_numeric(frame[col], errors="coerce")
    if frame.duplicated(["year"]).any():
        raise ValueError("EU27 trend data has duplicate years.")
    return frame


def load_metadata(data_dir: Path | str = DATA_DIR) -> dict:
    path = Path(data_dir) / "raw" / "eurostat_metadata.json"
    if not path.exists():
        raise FileNotFoundError(f"Required metadata file not found: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        raise ValueError(f"Could not parse metadata file {path}: {exc}") from exc


def load_dashboard_data(data_dir: Path | str = DATA_DIR) -> dict[str, object]:
    """Load all files used by the dashboard; never invent or impute observations."""
    return {
        "adoption": load_adoption_data(data_dir),
        "gap": load_gap_data(data_dir),
        "trend": load_trend_data(data_dir),
        "metadata": load_metadata(data_dir),
    }
