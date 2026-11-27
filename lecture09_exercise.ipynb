#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Interactive World Happiness Report 2023 dashboard."""

from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="World Happiness Report 2023",
    page_icon="🌍",
    layout="wide",
)

st.title("🌍 World Happiness Dashboard")
st.caption("Explore happiness scores and related factors across 63 countries | World Happiness Report 2023")

# Load the CSV from the same folder as this app.
DATA = Path(__file__).parent / "world_happiness_2023.csv"

@st.cache_data
def load_data(file_path):
    data = pd.read_csv(file_path)
    # Use clear, consistent names while retaining the dataset's original meaning.
    data = data.rename(columns={
        "Country name": "Country",
        "Regional indicator": "Region",
        "Ladder score": "Score",
        "Logged GDP per capita": "GDP",
        "Social support": "Social_Support",
        "Healthy life expectancy": "Life_Expectancy",
        "Freedom to make life choices": "Freedom",
        "Generosity": "Generosity",
        "Perceptions of corruption": "Corruption",
    })
    required = [
        "Country", "Region", "Score", "GDP", "Social_Support",
        "Life_Expectancy", "Freedom", "Generosity", "Corruption"
    ]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns in CSV: {', '.join(missing)}")
    for column in required[2:]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    data = data.dropna(subset=["Country", "Region", "Score"])
    return data

if not DATA.exists():
    st.error(
        f"Dataset not found: {DATA.name}. "
        "Place world_happiness_2023.csv in the same folder as minimal_app.py."
    )
    st.stop()

try:
    df = load_data(DATA)
except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

# Sidebar controls
with st.sidebar:
    st.header("Dashboard filters")
    regions = ["All Regions"] + sorted(df["Region"].dropna().unique().tolist())
    selected_region = st.selectbox("Select region", regions)
    top_n = st.slider("Number of countries to display", 5, min(25, len(df)), 15)
    st.markdown("---")
    st.caption("The charts and KPIs update when you change the region.")

filtered = df if selected_region == "All Regions" else df[df["Region"] == selected_region]

if filtered.empty:
    st.warning("No countries are available for this selection.")
    st.stop()

# Key performance indicators
global_average = df["Score"].mean()
regional_average = filtered["Score"].mean()
happiest_row = filtered.loc[filtered["Score"].idxmax()]
least_happy_row = filtered.loc[filtered["Score"].idxmin()]

k1, k2, k3, k4 = st.columns(4)
k1.metric("Countries", f"{len(filtered)}")
k2.metric("Average happiness score", f"{regional_average:.2f}",
          f"{regional_average - global_average:+.2f} vs global average")
k3.metric("Happiest country", happiest_row["Country"])
k4.metric("Lowest score", f'{least_happy_row["Score"]:.2f}',
          least_happy_row["Country"])

st.divider()

# Top countries chart
top = filtered.nlargest(top_n, "Score").sort_values("Score", ascending=True)
st.subheader(f"Top {min(top_n, len(filtered))} happiest countries")
bar_fig = px.bar(
    top,
    x="Score",
    y="Country",
    orientation="h",
    color="Score",
    color_continuous_scale="Viridis",
    labels={"Score": "Happiness score", "Country": ""},
    template="plotly_white",
)
bar_fig.update_layout(height=max(420, 30 * len(top)), coloraxis_showscale=False)
bar_fig.update_xaxes(range=[0, max(8, float(filtered["Score"].max()) + 0.2)])
st.plotly_chart(bar_fig, use_container_width=True)

st.divider()

# Explore relationships between happiness and contributing factors
st.subheader("What factors are associated with happiness?")
factor_labels = {
    "GDP": "Logged GDP per capita",
    "Social_Support": "Social support",
    "Life_Expectancy": "Healthy life expectancy",
    "Freedom": "Freedom to make life choices",
    "Generosity": "Generosity",
    "Corruption": "Perceptions of corruption",
}
selected_factor = st.selectbox(
    "Choose a factor to compare with happiness",
    options=list(factor_labels.keys()),
    format_func=lambda key: factor_labels[key],
)
scatter_fig = px.scatter(
    filtered,
    x=selected_factor,
    y="Score",
    hover_name="Country",
    color="Region",
    labels={selected_factor: factor_labels[selected_factor], "Score": "Happiness score"},
    title=f"Happiness score vs. {factor_labels[selected_factor]}",
    template="plotly_white",
)
st.plotly_chart(scatter_fig, use_container_width=True)

# Correlation matrix for numeric variables
st.subheader("Correlation between happiness factors")
numeric_columns = ["Score", "GDP", "Social_Support", "Life_Expectancy",
                   "Freedom", "Generosity", "Corruption"]
corr = filtered[numeric_columns].corr()
heatmap_fig = px.imshow(
    corr,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation matrix",
)
st.plotly_chart(heatmap_fig, use_container_width=True)

st.divider()

# Dataset table and download
st.subheader("Country-level data")
display_columns = ["Country", "Region", "Score", "GDP", "Social_Support",
                   "Life_Expectancy", "Freedom", "Generosity", "Corruption"]
st.dataframe(
    filtered[display_columns].sort_values("Score", ascending=False),
    use_container_width=True,
    hide_index=True,
)
csv_data = filtered[display_columns].to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered data as CSV",
    data=csv_data,
    file_name="world_happiness_filtered.csv",
    mime="text/csv",
)

st.caption("Data source: World Happiness Report 2023 dataset supplied with this assignment.")
st.caption("Built with Python, Streamlit, Pandas and Plotly.")
