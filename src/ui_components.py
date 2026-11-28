"""Small shared UI components and copy."""
from __future__ import annotations

import streamlit as st


def render_break_note(has_break: bool) -> None:
    if has_break:
        st.warning("† Eurostat marks at least one value in this comparison with `b` — break in time series. Interpret cross-wave comparisons cautiously.")


def render_methodology() -> None:
    with st.expander("Methodology, definitions and limits", expanded=False):
        st.markdown(
            """
            - **Small:** 10–49 persons employed; **Medium:** 50–249; **Large:** 250+.
            - **AI adoption:** enterprises reporting at least one Eurostat-defined AI technology, as a percentage of enterprises (`PC_ENT`). It does not measure usage intensity or impact.
            - **Survey waves:** 2021, 2023, 2024 and 2025. No 2022 observation is present; no interpolation is used.
            - **Gap:** Large adoption rate minus Small adoption rate, in percentage points (pp).
            - The survey population covers enterprises with 10 or more employees/persons employed in the covered economic activities. Micro-enterprises below 10 are outside this comparison.
            - EU27 aggregate is Eurostat's published aggregate, not the simple arithmetic mean of the 27 displayed country rates.
            - These are descriptive survey comparisons. They do not show that firm size causes AI adoption or that adoption causes productivity gains.
            - `† b` means Eurostat flags a break in the time series. Gaps remain displayed, with the flag visible, for transparent exploration.
            """
        )


def render_user_routes() -> None:
    with st.expander("How Mira can use this dashboard", expanded=False):
        st.markdown(
            """
            1. Compare adoption by country and firm size in **Enterprise Size Comparison**.
            2. Follow **Adoption Gap Ranking** across survey waves to see whether the large–small difference narrows or widens.
            3. Switch size groups in the **Country Adoption Heatmap** to find country exceptions and inspect the accompanying values table.
            """
        )
