"""Measure Python data filtering and Plotly figure construction separately from browser rendering."""
from __future__ import annotations

import json
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.charts import adoption_heatmap_chart, adoption_trend_chart, gap_ranking_chart, size_comparison_chart
from src.data_loader import load_dashboard_data
from src.transformations import get_gap_ranking, get_heatmap_matrix, get_size_comparison, get_trend_data


def main(repeats: int = 30) -> None:
    package = load_dashboard_data()
    adoption, gap, trend = package["adoption"], package["gap"], package["trend"]
    cases = {
        "trend_transform_plus_figure": lambda: adoption_trend_chart(get_trend_data(adoption, trend, "FR"), "France"),
        "country_size_filter_plus_figure": lambda: size_comparison_chart(get_size_comparison(adoption, "2025", ["DE", "DK", "FR", "RO", "SI"]), "2025"),
        "gap_filter_plus_figure": lambda: gap_ranking_chart(get_gap_ranking(gap, "2025", "Smallest gap first"), "2025"),
        "heatmap_transform_plus_figure": lambda: adoption_heatmap_chart(get_heatmap_matrix(adoption, "10-49"), adoption, "10-49"),
    }
    results = {"scope": "Python data transformation + Plotly figure construction; excludes Streamlit rerun/transport and browser rendering", "repeats": repeats, "median_ms": {}, "p90_ms": {}}
    for name, call in cases.items():
        durations = []
        for _ in range(repeats):
            start = time.perf_counter()
            call()
            durations.append((time.perf_counter() - start) * 1000)
        results["median_ms"][name] = round(statistics.median(durations), 3)
        results["p90_ms"][name] = round(sorted(durations)[int(0.9 * (len(durations) - 1))], 3)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
