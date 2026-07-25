# ==========================================================
# business_insights.py
# ==========================================================

import streamlit as st
import plotly.express as px


def show_business_insights(df):

    st.title("💼 Business Insights")
    st.caption("Business recommendations generated from housing market data.")

    st.divider()

    # ---------------------------------------------------
    # KPI Cards
    # ---------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Average Price",
        f"₹ {df['price'].mean():,.0f}"
    )

    c2.metric(
        "Highest Price",
        f"₹ {df['price'].max():,.0f}"
    )

    c3.metric(
        "Average Living Area",
        f"{df['living_area'].mean():,.0f} sq.ft"
    )

    c4.metric(
        "Average House Grade",
        round(df["house_grade"].mean(), 1)
    )

    st.divider()

    # ---------------------------------------------------
    # Top Locations
    # ---------------------------------------------------

    st.subheader("📍 Top Postal Codes by Average Price")

    location = (
        df.groupby("postal_code")["price"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        location,
        x="postal_code",
        y="price",
        color="price",
        title="Average House Price by Postal Code"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # Renovation Impact
    # ---------------------------------------------------

    st.subheader("🏡 Renovation Impact")

    renovation = (
        df.groupby("renovated")["price"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        renovation,
        x="renovated",
        y="price",
        color="renovated",
        title="Average Price by Renovation Status"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # Waterfront
    # ---------------------------------------------------

    st.subheader("🌊 Waterfront Properties")

    waterfront = (
        df.groupby("waterfront")["price"]
        .mean()
        .reset_index()
    )

    fig = px.pie(
        waterfront,
        names="waterfront",
        values="price",
        hole=0.45
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # House Grade
    # ---------------------------------------------------

    st.subheader("⭐ House Grade vs Average Price")

    grade = (
        df.groupby("house_grade")["price"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        grade,
        x="house_grade",
        y="price",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # Business Recommendations
    # ---------------------------------------------------

    st.subheader("📌 Business Recommendations")

    st.success(
        "✔ Premium-grade houses generate significantly higher prices."
    )

    st.success(
        "✔ Renovated properties generally achieve better market value."
    )

    st.success(
        "✔ Waterfront properties command premium prices."
    )

    st.success(
        "✔ Larger living areas contribute positively to house prices."
    )

    st.success(
        "✔ High-value postal codes are suitable targets for investment."
    )

    st.divider()

    # ---------------------------------------------------
    # Executive Summary
    # ---------------------------------------------------

    st.subheader("📄 Executive Summary")

    st.info(f"""
**Average Market Price:** ₹ {df['price'].mean():,.0f}

**Most Expensive Postal Code:** {location.iloc[0]['postal_code']}

**Highest Recorded Price:** ₹ {df['price'].max():,.0f}

**Average Living Area:** {df['living_area'].mean():,.0f} sq.ft

**Recommendation:** Focus investments on premium-grade,
renovated houses located in high-value postal code regions.
""")
