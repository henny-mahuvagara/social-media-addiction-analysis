import streamlit as st
import pandas as pd
import numpy as np 
import plotly.express as px
import plotly.figure_factory as ff

# PAGE CONFIG
st.set_page_config(
    page_title="Social Media Addiction Dashboard",
    page_icon="📊",
    layout="wide"
)

# LOAD DATA
df = pd.read_csv("data/social_media_addiction_synthetic_dataset.csv")

# SIDEBAR FILTERS

st.sidebar.header("🔍 Filter Dashboard")

selected_country = st.sidebar.multiselect(
    "Select Country",
    options=df["country"].unique(),
    default=df["country"].unique()
)

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["gender"].unique(),
    default=df["gender"].unique()
)

# FILTER DATAFRAME
filtered_df = df[
    (df["country"].isin(selected_country)) &
    (df["gender"].isin(selected_gender))
]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# TITLE
st.title("📊 Social Media Addiction Dashboard")
st.write(
    "Power BI style dashboard for analyzing social media usage patterns and addiction indicators."
)

# KPI CALCULATIONS
total_users = filtered_df.shape[0]
avg_screen_time = round(filtered_df["daily_screen_time_minutes"].mean(), 2)
avg_sleep = round(filtered_df["sleep_quality_1_5"].mean(), 2)
avg_sessions = round(filtered_df["sessions_per_day"].mean(), 2)

# KPI CARDS
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Users", total_users)
col2.metric("Avg Screen Time", f"{avg_screen_time} min")
col3.metric("Avg Sleep Quality", avg_sleep)
col4.metric("Avg Sessions/Day", avg_sessions)

st.divider()

# DATA PREVIEW
st.subheader("📂 Dataset Preview")
st.dataframe(filtered_df.head())

st.divider()

# TWO COLUMN ANALYTICS
col1, col2 = st.columns(2)

# LEFT COLUMN
with col1:
    st.subheader("📈 Screen Time Distribution")

    fig1 = px.histogram(
        filtered_df,
        x="daily_screen_time_minutes",
        nbins=25,
        color_discrete_sequence=["#636EFA"]
    )

    fig1.update_layout(
        template="plotly_dark",
        height=400
    )

    st.plotly_chart(fig1, use_container_width=True)

# RIGHT COLUMN
with col2:
    st.subheader("😴 Sleep Quality Distribution")

    fig2 = px.histogram(
        filtered_df,
        x="sleep_quality_1_5",
        nbins=5,
        color_discrete_sequence=["#00CC96"]
    )

    fig2.update_layout(
        template="plotly_dark",
        height=400
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.subheader("🌍 Country-wise Average Screen Time")

country_avg = (
    filtered_df.groupby("country")["daily_screen_time_minutes"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

fig4 = px.bar(
    country_avg,
    x="country",
    y="daily_screen_time_minutes",
    color="daily_screen_time_minutes",
    text="daily_screen_time_minutes",
    color_continuous_scale="Blues"
)

fig4.update_traces(
    texttemplate="%{text:.1f} min",
    textposition="outside"
)

fig4.update_layout(
    template="plotly_dark",
    xaxis_title="Country",
    yaxis_title="Average Screen Time (Minutes)",
    height=500,
    coloraxis_showscale=False,
    xaxis_tickangle=-45
)

st.plotly_chart(fig4, use_container_width=True)

st.divider()

st.subheader("📱 Most Used Social Media Platforms")

# SPLIT MULTIPLE PLATFORMS
platforms = (
    filtered_df["platforms_used"]
    .str.split(",", expand=True)
    .stack()
    .str.strip()
)

platform_counts = platforms.value_counts().reset_index()

platform_counts.columns = ["Platform", "Count"]

fig5 = px.pie(
    platform_counts,
    names="Platform",
    values="Count",
    hole=0.45
)

fig5.update_layout(
    template="plotly_dark",
    height=550
)

st.plotly_chart(fig5, use_container_width=True)

st.divider()

st.subheader("📊 Correlation Heatmap")

# SELECT NUMERIC COLUMNS
numeric_df = filtered_df.select_dtypes(include=['int64', 'float64'])

# CORRELATION MATRIX
corr_matrix = numeric_df.corr()

# HEATMAP
fig6 = ff.create_annotated_heatmap(
    z=corr_matrix.values,
    x=list(corr_matrix.columns),
    y=list(corr_matrix.index),
    annotation_text=np.round(corr_matrix.values, 2),
    colorscale='Blues',
    showscale=True
)

fig6.update_layout(
    template="plotly_dark",
    height=700
)

st.plotly_chart(fig6, use_container_width=True)