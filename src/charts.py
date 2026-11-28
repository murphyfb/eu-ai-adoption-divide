"""Plotly chart builders with visible values and explicit units."""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from .transformations import SIZE_LABELS, SIZE_ORDER

SIZE_COLORS = {
    "10-49": "#0072B2",   # blue
    "50-249": "#E69F00",  # orange
    "GE250": "#009E73",   # bluish green
}
SIZE_DASHES = {"10-49": "solid", "50-249": "dash", "GE250": "dot"}
SIZE_SYMBOLS = {"10-49": "circle", "50-249": "square", "GE250": "diamond"}
SIZE_PATTERNS = {"10-49": "", "50-249": "/", "GE250": "x"}
GAP_POSITIVE = "#0072B2"
GAP_NEGATIVE = "#D55E00"


def _base_layout(fig: go.Figure, height: int = 440) -> go.Figure:
    fig.update_layout(
        height=height,
        margin=dict(l=18, r=28, t=38, b=38),
        font=dict(family="Arial, sans-serif", size=13, color="#183044"),
        paper_bgcolor="white",
        plot_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        hovermode="closest",
    )
    fig.update_xaxes(showgrid=True, gridcolor="#E6EDF2", zerolinecolor="#8293A0")
    fig.update_yaxes(showgrid=False, zerolinecolor="#8293A0")
    return fig


def adoption_trend_chart(data: pd.DataFrame, geo_label: str) -> go.Figure:
    fig = go.Figure()
    for code in SIZE_ORDER:
        if code not in data:
            continue
        values = pd.to_numeric(data[code], errors="coerce")
        status = data.get(f"status_{code}", pd.Series("", index=data.index)).fillna("").astype(str)
        labels = [f"{v:.1f}%" + (" †" if "b" in flag else "") if pd.notna(v) else "" for v, flag in zip(values, status)]
        fig.add_trace(go.Scatter(
            x=data["year"].astype(str), y=values,
            mode="lines+markers+text", name=SIZE_LABELS[code],
            line=dict(color=SIZE_COLORS[code], width=3, dash=SIZE_DASHES[code]),
            marker=dict(size=9, symbol=SIZE_SYMBOLS[code]), text=labels,
            textposition="top center", cliponaxis=False,
            hovertemplate="%{x}<br>%{y:.2f}%<extra>%{fullData.name}</extra>",
        ))
    fig.update_layout(title=f"AI adoption across enterprise sizes — {geo_label}")
    fig.update_xaxes(title="Survey year", type="category", categoryorder="array", categoryarray=["2021", "2023", "2024", "2025"])
    fig.update_yaxes(title="AI adoption (% of enterprises)", range=[0, 90], ticksuffix="%")
    return _base_layout(fig, 410)


def size_comparison_chart(data: pd.DataFrame, year: str) -> go.Figure:
    fig = go.Figure()
    for code in SIZE_ORDER:
        part = data.loc[data["size_emp"].eq(code)].copy()
        if part.empty:
            continue
        status = part["status"].fillna("").astype(str)
        values = pd.to_numeric(part["value"], errors="coerce")
        text = [f"{v:.1f}%" + (" †" if "b" in s else "") for v, s in zip(values, status)]
        fig.add_trace(go.Bar(
            y=part["country_name"], x=values, orientation="h", name=SIZE_LABELS[code],
            marker=dict(color=SIZE_COLORS[code], pattern=dict(shape=SIZE_PATTERNS[code])),
            text=text, textposition="outside", cliponaxis=False,
            customdata=status,
            hovertemplate="%{y}<br>%{x:.2f}%<br>Status: %{customdata}<extra>%{fullData.name}</extra>",
        ))
    fig.update_layout(title=f"AI adoption by country and enterprise size — {year}", barmode="group")
    fig.update_xaxes(title="AI adoption (% of enterprises)", range=[0, 100], ticksuffix="%")
    fig.update_yaxes(title="EU country", autorange="reversed")
    return _base_layout(fig, max(440, 38 * max(1, data["geo"].nunique()) + 150))


def gap_ranking_chart(data: pd.DataFrame, year: str) -> go.Figure:
    part = data.copy()
    colors = [GAP_NEGATIVE if x < 0 else GAP_POSITIVE for x in part["large_minus_small_pp"]]
    labels = [f"{x:+.1f} pp" + (" †" if flag else "") for x, flag in zip(part["large_minus_small_pp"], part["has_break"])]
    fig = go.Figure(go.Bar(
        y=part["country_name"], x=part["large_minus_small_pp"], orientation="h",
        marker_color=colors, text=labels, textposition="outside", cliponaxis=False,
        customdata=part[["has_break", "small_status", "large_status"]].to_numpy(),
        hovertemplate=("%{y}<br>Large − Small: %{x:+.2f} percentage points"
                       "<br>Break flagged: %{customdata[0]}"
                       "<br>Small status: %{customdata[1]}"
                       "<br>Large status: %{customdata[2]}<extra></extra>"),
    ))
    fig.add_vline(x=0, line_color="#283845", line_width=1.5)
    fig.update_layout(title=f"Large − Small AI adoption gap by country — {year}")
    fig.update_xaxes(title="Large − Small gap (pp)", ticksuffix=" pp", zeroline=True)
    fig.update_yaxes(
        title="EU country", autorange="reversed", categoryorder="array",
        categoryarray=part["country_name"].tolist(),
    )
    return _base_layout(fig, max(470, 31 * max(1, len(part)) + 160))


def adoption_heatmap_chart(matrix: pd.DataFrame, adoption: pd.DataFrame, size_code: str) -> go.Figure:
    years = [str(y) for y in matrix.columns]
    countries = matrix.index.get_level_values("country_name").tolist()
    z = matrix.to_numpy(dtype=float)
    status_lookup = adoption.loc[adoption["size_emp"].eq(size_code)].set_index(["country_name", "year"])["status"].to_dict()
    text = []
    for country, row in zip(countries, z):
        labels = []
        for year, val in zip(years, row):
            if pd.isna(val):
                labels.append("—")
            else:
                break_mark = " †" if "b" in str(status_lookup.get((country, year), "")) else ""
                labels.append(f"{val:.1f}%{break_mark}")
        text.append(labels)
    fig = go.Figure(go.Heatmap(
        z=z, x=years, y=countries, zmin=0, zmax=80,
        # Keep every cell fill light enough for the permanent dark value labels.
        colorscale=[[0, "#FFFFFF"], [0.25, "#F7FBFF"], [0.5, "#E6F0F8"], [0.75, "#D6E7F3"], [1, "#C6DBEF"]],
        colorbar=dict(
            title=dict(text="Adoption (%)", side="top"), orientation="h",
            x=0.5, xanchor="center", y=-0.17, yanchor="top", len=0.72,
            thickness=10, ticksuffix="%", tickvals=[0, 20, 40, 60, 80],
        ),
        text=text, texttemplate="%{text}",
        textfont=dict(size=11, color="#112233"),
        customdata=z,
        hovertemplate="%{y}<br>Survey year: %{x}<br>Adoption: %{z:.2f}%<extra></extra>",
    ))
    fig.update_layout(title=f"Country adoption heatmap — {SIZE_LABELS[size_code]}")
    fig.update_xaxes(title="Survey year", type="category", categoryorder="array", categoryarray=["2021", "2023", "2024", "2025"])
    fig.update_yaxes(title="EU country", autorange="reversed")
    fig = _base_layout(fig, max(560, 25 * len(countries) + 140))
    fig.update_layout(margin=dict(l=18, r=18, t=48, b=88))
    return fig
