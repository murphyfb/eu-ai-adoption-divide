from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

from src.charts import adoption_heatmap_chart, adoption_trend_chart, gap_ranking_chart, size_comparison_chart
from src.data_loader import DATA_DIR, load_dashboard_data
from src.transformations import (
    SIZE_LABELS,
    get_gap_ranking,
    get_heatmap_matrix,
    get_size_comparison,
    get_trend_data,
)
from src.ui_components import render_break_note, render_methodology, render_user_routes

st.set_page_config(page_title="Europe's AI Adoption Divide", page_icon="📊", layout="wide", initial_sidebar_state="expanded")
st.markdown(
    """
    <style>
      .block-container {max-width: 1500px; padding-top: 1.4rem; padding-bottom: 2rem;}
      h1, h2, h3 {letter-spacing: -0.02em;}
      .lede {font-size: 1.08rem; color: #405363; max-width: 980px;}
      [data-testid="stMetric"] {background: #F4F8FA; padding: 1rem 1.1rem; border-radius: .55rem; border-left: 4px solid #0072B2;}
      @media (max-width: 700px) {.block-container {padding-left: 1rem; padding-right: 1rem;}}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Loading the Eurostat data package…")
def get_data(data_dir: str) -> dict[str, object]:
    return load_dashboard_data(Path(data_dir))


data_root = Path(os.environ.get("UTS_AI_DATA_DIR", str(DATA_DIR)))
try:
    package = get_data(str(data_root))
except (FileNotFoundError, ValueError) as exc:
    st.error(f"The dashboard could not load its data package. {exc}")
    st.info("Restore the source and processed files under the project's `data/` directory, then reload this page.")
    st.stop()

adoption: pd.DataFrame = package["adoption"]
gap: pd.DataFrame = package["gap"]
trend: pd.DataFrame = package["trend"]
metadata: dict = package["metadata"]

st.title("Europe's AI Adoption Divide")
st.markdown("**Exploring enterprise AI adoption across the European Union, 2021–2025.**")
st.markdown(
    "**Research question:** From 2021 to 2025, did AI adoption among EU enterprises become more broadly distributed across firm sizes, or did the adoption gap between large and small enterprises persist or widen?"
)
st.markdown('<p class="lede">For Mira, an EU Digital Policy Analyst: compare adoption across countries and enterprise sizes, then inspect whether the published large–small gap is narrowing or widening.</p>', unsafe_allow_html=True)

available_years = sorted(adoption["year"].unique())
aggregate_row = trend.set_index("year")
first_year, last_year = available_years[0], available_years[-1]
start_gap = float(aggregate_row.loc[first_year, "large_minus_small_pp"])
end_gap = float(aggregate_row.loc[last_year, "large_minus_small_pp"])
gap_delta = end_gap - start_gap

st.subheader("Introduction")
st.markdown(
    f"Across the four available survey waves, the published EU27 large–small adoption gap **widened from {start_gap:.2f} pp in {first_year} to {end_gap:.2f} pp in {last_year}** (+{gap_delta:.2f} pp). Adoption increased in each size group over that span, while larger enterprises remained ahead. The data supports a descriptive account of a persistent, widening size divide; it does not explain its causes."
)

smallest = float(aggregate_row.loc[last_year, "10-49"])
medium = float(aggregate_row.loc[last_year, "50-249"])
largest = float(aggregate_row.loc[last_year, "GE250"])
k1, k2, k3, k4 = st.columns(4)
k1.metric(f"Small · {last_year}", f"{smallest:.2f}%", "10–49 persons employed")
k2.metric(f"Medium · {last_year}", f"{medium:.2f}%", "50–249 persons employed")
k3.metric(f"Large · {last_year}", f"{largest:.2f}%", "250+ persons employed")
k4.metric(f"Large–Small gap · {last_year}", f"{end_gap:.2f} pp", f"{gap_delta:+.2f} pp since {first_year}")
st.caption("Opening finding: Eurostat's published EU27 aggregate. It is not the simple arithmetic mean of the 27 country percentages.")
render_user_routes()

st.header("AI Adoption Trend")
st.markdown("The EU27 aggregate shows the overall pattern. Select a country to inspect its own reported rates; 2022 is not filled in because no observation is present.")
country_labels = {"EU27_2020": "EU27 aggregate"}
country_labels.update({r.geo: r.country_name for r in adoption[["geo", "country_name"]].drop_duplicates().itertuples(index=False)})
trend_choice = st.selectbox("Trend geography", options=list(country_labels), format_func=lambda code: country_labels[code], key="trend_geo")
trend_frame = get_trend_data(adoption, trend, trend_choice)
if trend_frame.empty:
    st.info("No observations are available for this geography and survey wave selection.")
else:
    st.plotly_chart(adoption_trend_chart(trend_frame, country_labels[trend_choice]), width="stretch", config={"responsive": True, "displayModeBar": False})
    if trend_choice != "EU27_2020" and any(
        trend_frame.get(f"status_{size}", pd.Series("", index=trend_frame.index)).astype(str).str.contains("b", regex=False).any()
        for size in ["10-49", "50-249", "GE250"]
    ):
        st.warning("† This country trend includes at least one Eurostat `b` break-in-series observation. The affected point is marked; interpret the cross-wave line cautiously.")
    readable_trend = trend_frame.rename(columns={"year": "Survey year", "10-49": "Small 10–49 (%)", "50-249": "Medium 50–249 (%)", "GE250": "Large 250+ (%)"})
    st.dataframe(readable_trend, hide_index=True, width="stretch")

left, right = st.columns([1.35, 1])
with left:
    st.header("Enterprise Size Comparison")
    st.markdown("Compare up to eight countries in one survey wave. Values are enterprise percentages; `†` marks a Eurostat time-series break.")
    comparison_year = st.selectbox("Survey year", options=available_years, index=len(available_years)-1, key="comparison_year")
    all_countries = adoption[["geo", "country_name"]].drop_duplicates().sort_values("country_name")
    country_name_map = all_countries.set_index("geo")["country_name"].to_dict()
    default_codes = [code for code in ["DE", "DK", "FR", "RO", "SI"] if code in country_name_map]
    selected_codes = st.multiselect(
        "Countries (up to 8)", options=all_countries["geo"].tolist(), default=default_codes,
        format_func=lambda code: country_name_map[code], max_selections=8, key="comparison_countries",
    )
    if not selected_codes:
        st.info("Select one or more countries to compare enterprise sizes.")
    else:
        compare = get_size_comparison(adoption, comparison_year, selected_codes)
        if compare.empty:
            st.info("No valid observations match this year and country selection.")
        else:
            st.plotly_chart(size_comparison_chart(compare, comparison_year), width="stretch", config={"responsive": True, "displayModeBar": False})
            render_break_note(compare["status"].astype(str).str.contains("b", regex=False).any())

with right:
    st.header("Adoption Gap Ranking")
    st.markdown("Rank countries by **Large − Small** adoption, in percentage points. Positive values mean the 250+ group has a higher reported rate.")
    gap_year = st.selectbox("Gap survey year", options=available_years, index=len(available_years)-1, key="gap_year")
    gap_order = st.radio("Order", ["Largest gap first", "Smallest gap first"], horizontal=True, key="gap_order")
    ranked = get_gap_ranking(gap, gap_year, gap_order)
    if ranked.empty:
        st.info("No country gap values are available for this survey wave.")
    else:
        st.plotly_chart(gap_ranking_chart(ranked, gap_year), width="stretch", config={"responsive": True, "displayModeBar": False})
        extremes = ranked.sort_values("large_minus_small_pp")
        st.caption(f"Smallest: {extremes.iloc[0].country_name} ({extremes.iloc[0].large_minus_small_pp:+.2f} pp) · Largest: {extremes.iloc[-1].country_name} ({extremes.iloc[-1].large_minus_small_pp:+.2f} pp). † indicates a break flag in the gap inputs.")

st.header("Country Adoption Heatmap")
st.markdown("Scan the same 27 EU countries across actual survey waves. The scale is fixed from 0% to 80% so colours remain comparable when the size group changes.")
heat_size = st.selectbox("Enterprise size", options=["10-49", "50-249", "GE250"], format_func=lambda code: SIZE_LABELS[code], key="heat_size")
matrix = get_heatmap_matrix(adoption, heat_size)
if matrix.empty:
    st.info("No observations are available for this enterprise size.")
else:
    st.plotly_chart(adoption_heatmap_chart(matrix, adoption, heat_size), width="stretch", config={"responsive": True, "displayModeBar": False})
    values = matrix.reset_index().rename(columns={"country_name": "Country", "geo": "Eurostat code"})
    st.dataframe(values, hide_index=True, width="stretch")
    render_break_note(adoption.loc[adoption["size_emp"].eq(heat_size), "status"].astype(str).str.contains("b", regex=False).any())

st.header("Methodology and Limitations")
render_methodology()

st.header("Data Sources")
source_url = metadata.get("source_url", "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_eb_ai")
downloaded = metadata.get("downloaded_at_utc", "NEEDS VERIFICATION")
try:
    refreshed = datetime.fromisoformat(downloaded.replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M UTC")
except (TypeError, ValueError):
    refreshed = str(downloaded)
st.markdown(f"- **Source:** [Eurostat `isoc_eb_ai`]({source_url}) · [dataset page](https://ec.europa.eu/eurostat/web/products-datasets/-/isoc_eb_ai)")
st.markdown(f"- **Last local source refresh:** {refreshed} · API dataset updated: {metadata.get('last_updated', 'NEEDS VERIFICATION')}")
st.caption("Source data and transformations are included in this project's data package. Dataset DOI: 10.2908/isoc_eb_ai.")
