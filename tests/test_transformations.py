import pandas as pd

from src.charts import adoption_heatmap_chart, adoption_trend_chart, gap_ranking_chart, size_comparison_chart
from src.charts import SIZE_DASHES, SIZE_PATTERNS, SIZE_SYMBOLS
from src.transformations import (
    compute_gap_data,
    filter_adoption,
    filter_by_countries,
    filter_by_year,
    get_gap_ranking,
    get_heatmap_matrix,
    get_size_comparison,
    get_trend_data,
)
from src.data_loader import load_dashboard_data


DATA = load_dashboard_data()
ADOPTION = DATA["adoption"]
GAP = DATA["gap"]
TREND = DATA["trend"]


def test_year_filter_uses_only_real_survey_waves():
    assert set(ADOPTION.year.unique()) == {"2021", "2023", "2024", "2025"}
    assert filter_by_year(ADOPTION, "2024").year.astype(str).unique().tolist() == ["2024"]
    assert filter_by_year(ADOPTION, "2022").empty


def test_country_filter_and_empty_selection():
    assert set(filter_by_countries(ADOPTION, ["DK"]).geo) == {"DK"}
    assert filter_by_countries(ADOPTION, []).empty
    assert filter_adoption(ADOPTION, "2025", [], ["10-49"]).empty


def test_size_comparison_filter_returns_selected_actual_rows():
    result = get_size_comparison(ADOPTION, "2025", ["DK", "RO"])
    assert len(result) == 6
    assert set(result.geo) == {"DK", "RO"}
    assert set(result.year) == {"2025"}
    assert set(result.size_emp) == {"10-49", "50-249", "GE250"}


def test_gap_computation_matches_published_gap_file_and_keeps_break_status():
    derived = compute_gap_data(ADOPTION)
    merged = derived.merge(GAP[["geo", "year", "large_minus_small_pp", "has_break"]], on=["geo", "year"], suffixes=("_derived", "_file"))
    assert len(merged) == len(GAP)
    assert (merged.large_minus_small_pp_derived.sub(merged.large_minus_small_pp_file).abs() < 1e-10).all()
    assert (merged.has_break_derived == merged.has_break_file).all()
    assert merged.has_break_derived.sum() == 3
    assert set(GAP.loc[GAP.has_break, "geo"]) == {"FR", "SE", "NL"}


def test_gap_sort_order_and_signs_are_preserved():
    largest = get_gap_ranking(GAP, "2025", "Largest gap first")
    smallest = get_gap_ranking(GAP, "2025", "Smallest gap first")
    assert largest.large_minus_small_pp.is_monotonic_decreasing
    assert smallest.large_minus_small_pp.is_monotonic_increasing
    assert (largest.large_minus_small_pp == largest["GE250"] - largest["10-49"]).all()


def test_country_trend_equals_source_rows_and_no_2022_interpolation():
    result = get_trend_data(ADOPTION, TREND, "DK")
    source = ADOPTION.loc[ADOPTION.geo.eq("DK")].pivot(index="year", columns="size_emp", values="value").sort_index()
    assert result.year.tolist() == ["2021", "2023", "2024", "2025"]
    for code in ["10-49", "50-249", "GE250"]:
        assert result[code].tolist() == source[code].tolist()
    assert "2022" not in result.year.tolist()


def test_country_trend_preserves_break_flags_for_labels():
    result = get_trend_data(ADOPTION, TREND, "FR")
    chart = adoption_trend_chart(result, "France")
    assert result.loc[result.year.astype(str).eq("2023"), "status_10-49"].iloc[0] == "b"
    small_trace = next(trace for trace in chart.data if trace.name == "Small (10–49)")
    assert any("†" in label for label in small_trace.text)
    assert "2022" not in list(small_trace.x)


def test_eu_aggregate_trend_is_directly_from_saved_aggregate_csv():
    result = get_trend_data(ADOPTION, TREND, "EU27_2020")
    assert result["10-49"].tolist() == TREND["10-49"].tolist()
    assert result["GE250"].tolist() == TREND["GE250"].tolist()


def test_heatmap_matrix_and_size_selector():
    matrix = get_heatmap_matrix(ADOPTION, "10-49")
    assert matrix.shape == (27, 4)
    assert matrix.columns.tolist() == ["2021", "2023", "2024", "2025"]
    with __import__("pytest").raises(ValueError):
        get_heatmap_matrix(ADOPTION, "0-9")


def test_chart_inputs_match_filtered_data():
    year_rows = get_size_comparison(ADOPTION, "2025", ["DK", "RO"])
    comparison = size_comparison_chart(year_rows, "2025")
    plotted = sorted(v for trace in comparison.data for v in trace.x)
    assert plotted == sorted(year_rows.value.tolist())

    trend_data = get_trend_data(ADOPTION, TREND, "EU27_2020")
    trend_chart = adoption_trend_chart(trend_data, "EU27 aggregate")
    assert list(trend_chart.data[0].y) == trend_data["10-49"].tolist()

    gap_rows = get_gap_ranking(GAP, "2025")
    gap_chart = gap_ranking_chart(gap_rows, "2025")
    assert list(gap_chart.data[0].x) == gap_rows.large_minus_small_pp.tolist()

    heat_matrix = get_heatmap_matrix(ADOPTION, "10-49")
    heat_chart = adoption_heatmap_chart(heat_matrix, ADOPTION, "10-49")
    assert heat_chart.data[0].z.tolist() == heat_matrix.to_numpy().tolist()
    assert heat_chart.data[0].zmin == 0
    assert heat_chart.data[0].zmax == 80
    assert heat_chart.data[0].texttemplate == "%{text}"


def test_firm_size_charts_have_non_color_cues():
    trend_data = get_trend_data(ADOPTION, TREND, "EU27_2020")
    line = adoption_trend_chart(trend_data, "EU27 aggregate")
    for trace in line.data:
        code = {"Small (10–49)": "10-49", "Medium (50–249)": "50-249", "Large (250+)": "GE250"}[trace.name]
        assert trace.line.dash == SIZE_DASHES[code]
        assert trace.marker.symbol == SIZE_SYMBOLS[code]

    bars_data = get_size_comparison(ADOPTION, "2025", ["DK"])
    bars = size_comparison_chart(bars_data, "2025")
    for trace in bars.data:
        code = {"Small (10–49)": "10-49", "Medium (50–249)": "50-249", "Large (250+)": "GE250"}[trace.name]
        assert trace.marker.pattern.shape == SIZE_PATTERNS[code]


def test_gap_chart_has_zero_reference_and_visible_signed_percentage_point_labels():
    gap_rows = get_gap_ranking(GAP, "2025")
    chart = gap_ranking_chart(gap_rows, "2025")
    assert any(shape.type == "line" and shape.x0 == 0 and shape.x1 == 0 for shape in chart.layout.shapes)
    assert all("pp" in label and label[0] in "+-" for label in chart.data[0].text)
    assert list(chart.layout.yaxis.categoryarray) == gap_rows.country_name.tolist()
