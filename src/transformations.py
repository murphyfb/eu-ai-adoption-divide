"""Reusable filters and derived measures for the dashboard."""
from __future__ import annotations

import pandas as pd

SIZE_LABELS = {
    "10-49": "Small (10–49)",
    "50-249": "Medium (50–249)",
    "GE250": "Large (250+)",
}
SIZE_ORDER = ["10-49", "50-249", "GE250"]


def filter_by_year(frame: pd.DataFrame, year: str | int) -> pd.DataFrame:
    return frame.loc[frame["year"].astype(str).eq(str(year))].copy()


def filter_by_countries(frame: pd.DataFrame, countries: list[str] | tuple[str, ...] | None) -> pd.DataFrame:
    if not countries:
        return frame.iloc[0:0].copy()
    return frame.loc[frame["geo"].isin(countries)].copy()


def filter_adoption(
    frame: pd.DataFrame,
    year: str | int | None = None,
    countries: list[str] | tuple[str, ...] | None = None,
    size_codes: list[str] | tuple[str, ...] | None = None,
) -> pd.DataFrame:
    result = frame.copy()
    if year is not None:
        result = result.loc[result["year"].astype(str).eq(str(year))]
    if countries is not None:
        result = filter_by_countries(result, countries)
    if size_codes is not None:
        result = result.loc[result["size_emp"].isin(size_codes)]
    return result.copy()


def compute_gap_data(adoption: pd.DataFrame) -> pd.DataFrame:
    """Recompute country-year size rates, break flags, and Large − Small pp gaps."""
    value_wide = adoption.pivot(index=["geo", "country_name", "year"], columns="size_emp", values="value").reset_index()
    status_wide = adoption.pivot(index=["geo", "country_name", "year"], columns="size_emp", values="status").reset_index()
    for code in SIZE_ORDER:
        if code not in value_wide or code not in status_wide:
            raise ValueError(f"Cannot calculate size gap; missing size category {code}.")
    result = value_wide[["geo", "country_name", "year", *SIZE_ORDER]].copy()
    result = result.rename(columns={
        "10-49": "small_rate_pct", "50-249": "medium_rate_pct", "GE250": "large_rate_pct"
    })
    result["small_status"] = status_wide["10-49"].fillna("")
    result["medium_status"] = status_wide["50-249"].fillna("")
    result["large_status"] = status_wide["GE250"].fillna("")
    status_columns = ["small_status", "medium_status", "large_status"]
    result["has_break"] = result[status_columns].apply(
        lambda row: row.astype(str).str.contains("b", regex=False).any(), axis=1
    )
    result["large_minus_small_pp"] = result["large_rate_pct"] - result["small_rate_pct"]
    return result.sort_values(["year", "large_minus_small_pp"], ascending=[True, False]).reset_index(drop=True)


def get_gap_ranking(gap: pd.DataFrame, year: str | int, order: str = "Largest gap first") -> pd.DataFrame:
    selected = filter_by_year(gap, year)
    ascending = order == "Smallest gap first"
    return selected.sort_values("large_minus_small_pp", ascending=ascending).reset_index(drop=True)


def get_trend_data(adoption: pd.DataFrame, aggregate: pd.DataFrame, geo: str) -> pd.DataFrame:
    if geo == "EU27_2020":
        out = aggregate[["year", *SIZE_ORDER]].copy()
    else:
        subset = adoption.loc[adoption["geo"].eq(geo)]
        if subset.empty:
            return pd.DataFrame(columns=["year", *SIZE_ORDER])
        out = subset.pivot(index="year", columns="size_emp", values="value").reset_index()
        status = subset.pivot(index="year", columns="size_emp", values="status").reset_index()
        for code in SIZE_ORDER:
            if code not in out:
                out[code] = pd.NA
            if code in status:
                out[f"status_{code}"] = status[code].fillna("")
            else:
                out[f"status_{code}"] = ""
        out = out[["year", *SIZE_ORDER, *(f"status_{code}" for code in SIZE_ORDER)]]
    return out.sort_values("year").reset_index(drop=True)


def get_heatmap_matrix(adoption: pd.DataFrame, size_code: str) -> pd.DataFrame:
    if size_code not in SIZE_ORDER:
        raise ValueError(f"Unknown enterprise size code: {size_code}")
    subset = adoption.loc[adoption["size_emp"].eq(size_code)]
    matrix = subset.pivot(index=["geo", "country_name"], columns="year", values="value")
    return matrix.reindex(columns=sorted(matrix.columns.astype(str))).sort_index(level="country_name")


def get_size_comparison(adoption: pd.DataFrame, year: str | int, countries: list[str]) -> pd.DataFrame:
    selected = filter_adoption(adoption, year=year, countries=countries, size_codes=SIZE_ORDER)
    return selected.sort_values(["country_name", "size_emp"], key=lambda col: col.map({s: i for i, s in enumerate(SIZE_ORDER)}).fillna(99) if col.name == "size_emp" else col)
