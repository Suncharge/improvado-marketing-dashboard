import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Marketing Performance Dashboard",
    page_icon="📊",
    layout="wide"
)
st.caption("Prepared by Aqsat Asif")

# --------------------------------------------------
# Load Data
# --------------------------------------------------

df = pd.read_csv("unified_ads.csv")
df["date"] = pd.to_datetime(df["date"])


# --------------------------------------------------
# Platform Filter
# --------------------------------------------------

platform_filter = st.multiselect(
    "Select Platform",
    options=df["platform"].unique(),
    default=df["platform"].unique()
)

df = df[df["platform"].isin(platform_filter)]


# --------------------------------------------------
# KPI Calculations
# --------------------------------------------------

total_spend = df["cost"].sum()
total_impressions = df["impressions"].sum()
total_clicks = df["clicks"].sum()
total_conversions = df["conversions"].sum()

overall_ctr = (total_clicks / total_impressions) * 100
overall_cpa = total_spend / total_conversions
overall_cvr = (total_conversions / total_clicks) * 100

# --------------------------------------------------
# Dashboard Title
# --------------------------------------------------

st.title("Cross-Channel Marketing Performance Dashboard")

st.markdown("""
This dashboard integrates advertising performance data from Facebook Ads,
Google Ads, and TikTok Ads to evaluate cross-channel marketing effectiveness.
""")

# --------------------------------------------------
# KPI Cards
# --------------------------------------------------

st.subheader("Executive Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Spend", f"${total_spend:,.2f}")

with col2:
    st.metric("Total Impressions", f"{total_impressions:,.0f}")

with col3:
    st.metric("Total Clicks", f"{total_clicks:,.0f}")

col4, col5, col6, col7 = st.columns(4)

with col4:
    st.metric("Total Conversions", f"{total_conversions:,.0f}")

with col5:
    st.metric("CTR", f"{overall_ctr:.2f}%")

with col6:
    st.metric("CPA", f"${overall_cpa:.2f}")

with col7:
    st.metric("CVR", f"{overall_cvr:.2f}%")

# --------------------------------------------------
# Platform Metrics
# --------------------------------------------------

platform_metrics = (
    df.groupby("platform")
    .agg({
        "impressions": "sum",
        "clicks": "sum",
        "cost": "sum",
        "conversions": "sum"
    })
)

platform_metrics["CTR"] = (
    platform_metrics["clicks"]
    / platform_metrics["impressions"]
) * 100

platform_metrics["CPA"] = (
    platform_metrics["cost"]
    / platform_metrics["conversions"]
)

platform_metrics["CVR"] = (
    platform_metrics["conversions"]
    / platform_metrics["clicks"]
) * 100

platform_metrics = platform_metrics.reset_index()

# --------------------------------------------------
# Platform Performance
# --------------------------------------------------

st.subheader("Platform Performance")

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        platform_metrics,
        x="platform",
        y="cost",
        text_auto=".0f",
        title="Spend by Platform"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        platform_metrics,
        x="platform",
        y="conversions",
        text_auto=".0f",
        title="Conversions by Platform"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Efficiency Metrics
# --------------------------------------------------

c3, c4 = st.columns(2)

with c3:
    fig = px.bar(
        platform_metrics,
        x="platform",
        y="CTR",
        text_auto=".2f",
        title="CTR by Platform"
    )

    st.plotly_chart(fig, use_container_width=True)

with c4:
    fig = px.bar(
        platform_metrics,
        x="platform",
        y="CPA",
        text_auto=".2f",
        title="CPA by Platform"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Daily Conversion Trend
# --------------------------------------------------

st.subheader("Performance Trend")

daily_conv = (
    df.groupby("date")["conversions"]
    .sum()
    .reset_index()
)

fig = px.line(
    daily_conv,
    x="date",
    y="conversions",
    markers=True,
    title="Daily Conversion Trend"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Top Campaigns
# --------------------------------------------------

st.subheader("Top Performing Campaigns")

top_campaigns = (
    df.groupby(
        ["platform", "campaign_name"]
    )["conversions"]
    .sum()
    .reset_index()
    .sort_values(
        "conversions",
        ascending=False
    )
    .head(10)
)

fig = px.bar(
    top_campaigns,
    x="campaign_name",
    y="conversions",
    color="platform",
    text_auto=".0f",
    title="Top 10 Campaigns by Conversions"
)

fig.update_layout(
    xaxis_tickangle=-30
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# Business Insights
# --------------------------------------------------

st.subheader("Business Insights")

st.markdown("""
### Key Findings

- TikTok generated the highest reach and conversion volume.

- Google achieved the highest conversion rate, indicating stronger conversion intent.

- Facebook delivered the lowest Cost Per Acquisition (CPA), making it the most cost-efficient acquisition channel.

- TikTok generated the largest share of traffic but showed the lowest conversion efficiency.

### Recommendations

1. Continue leveraging TikTok for awareness and reach-focused campaigns.

2. Increase investment in Google for conversion-focused objectives.

3. Scale Facebook campaigns due to strong acquisition efficiency.

4. Optimize TikTok audience targeting and landing-page experience.
""")

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Marketing Data Analyst Technical Assignment | Improvado"
)