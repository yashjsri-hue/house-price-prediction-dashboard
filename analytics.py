# ==========================================================
# analytics.py
# ==========================================================

import streamlit as st
import plotly.express as px


def show_analytics(df):

    st.title("📊 Analytics Dashboard")
    st.caption("Explore the housing dataset interactively.")

    st.divider()

    # -----------------------------
    # Dataset Overview
    # -----------------------------
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows", df.shape[0])
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing Values", int(df.isnull().sum().sum()))
    c4.metric("Duplicate Rows", int(df.duplicated().sum()))

    st.divider()

    # -----------------------------
    # Statistical Summary
    # -----------------------------
    st.subheader("📈 Statistical Summary")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    st.divider()

    # -----------------------------
    # Price Distribution
    # -----------------------------
    st.subheader("💰 House Price Distribution")

    fig = px.histogram(
        df,
        x="price",
        nbins=40,
        title="House Price Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------------
    # Bedrooms vs Price
    # -----------------------------
    st.subheader("🛏 Bedrooms vs Price")

    fig = px.box(
        df,
        x="bedrooms",
        y="price",
        color="bedrooms"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------------
    # Grade Distribution
    # -----------------------------
    st.subheader("🏠 House Grade")

    fig = px.histogram(
        df,
        x="house_grade",
        color="house_grade"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------------
    # Built Year
    # -----------------------------
    st.subheader("📅 Built Year Distribution")

    fig = px.histogram(
        df,
        x="built_year",
        nbins=30
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------------
    # Correlation Heatmap
    # -----------------------------
    st.subheader("🔥 Correlation Heatmap")

    corr = df.select_dtypes(include="number").corr()

    fig = px.imshow(
        corr,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu_r"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -----------------------------
    # Dataset Preview
    # -----------------------------
    st.subheader("📋 Dataset Preview")

    st.dataframe(
        df.head(20),
        use_container_width=True
    )
