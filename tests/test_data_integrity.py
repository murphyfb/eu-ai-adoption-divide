import hashlib
import json
from pathlib import Path

import pandas as pd
import pytest

from src.data_loader import DATA_DIR, load_adoption_data, load_dashboard_data, load_gap_data
from scripts.validate_eurostat import unravel_jsonstat


ROOT = Path(__file__).resolve().parents[1]


def test_dashboard_data_loads_and_has_core_fields():
    data = load_dashboard_data()
    assert {"adoption", "gap", "trend", "metadata"} <= data.keys()
    assert {"geo", "year", "size_emp", "indic_is", "unit", "freq", "value", "status"} <= set(data["adoption"].columns)
    assert len(data["adoption"]) == 324


def test_unique_keys_and_adoption_value_range():
    adoption = load_adoption_data()
    assert not adoption.duplicated(["geo", "year", "size_emp"]).any()
    assert adoption.value.between(0, 100).all()


def test_saved_gap_is_large_minus_small_and_has_break_marker():
    gap = load_gap_data()
    assert ((gap["GE250"] - gap["10-49"] - gap["large_minus_small_pp"]).abs() < 1e-10).all()
    assert gap.has_break.sum() == 3
    assert set(gap.loc[gap.has_break, "year"].astype(str)) == {"2023", "2025"}


def test_break_flags_and_status_are_retained_for_known_cases():
    adoption = load_adoption_data()
    expected = {("FR", "2023"), ("SE", "2023"), ("NL", "2025")}
    flagged = adoption.loc[adoption.status.eq("b"), ["geo", "year"]].drop_duplicates()
    assert set(map(tuple, flagged.astype(str).to_numpy())) == expected
    assert len(adoption.loc[adoption.status.eq("b")]) == 7


def test_source_snapshot_is_not_modified_and_matches_metadata_hash():
    metadata = json.loads((DATA_DIR / "raw" / "eurostat_metadata.json").read_text(encoding="utf-8"))
    raw = DATA_DIR / "raw" / "eurostat_isoc_eb_ai.json"
    assert hashlib.sha256(raw.read_bytes()).hexdigest() == metadata["raw_response_sha256"]


def test_jsonstat_dimension_indices_not_object_order_define_categories():
    sample = {
        "id": ["a", "b"],
        "dimension": {
            "a": {"category": {"index": {"y": 1, "x": 0}}},
            "b": {"category": {"index": {"u": 1, "v": 0}}},
        },
        "value": [10, 11, 20, 21],
        "status": {"3": "b"},
    }
    frame = unravel_jsonstat(sample)
    observed = {(r.a, r.b): (r.value, r.status) for r in frame.itertuples(index=False)}
    assert observed == {("x", "v"): (10, ""), ("x", "u"): (11, ""), ("y", "v"): (20, ""), ("y", "u"): (21, "b")}


def test_bad_or_missing_data_files_fail_with_clear_errors(tmp_path):
    with pytest.raises(FileNotFoundError, match="not found"):
        load_adoption_data(tmp_path)
    (tmp_path / "processed").mkdir()
    (tmp_path / "processed" / "eurostat_ai_adoption.csv").write_text("geo,year\nDK,2025\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing required columns"):
        load_adoption_data(tmp_path)


