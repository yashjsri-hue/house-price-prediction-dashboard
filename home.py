# ==========================================================
# home.py
# House Price Prediction Dashboard - Home Page
# ==========================================================

import streamlit as st
import pandas as pd


def show_home(df: pd.DataFrame):

    target_column = "price"

    # -------------------------------------------------------
    # Page Title
    # -------------------------------------------------------

    st.title("🏠 House Price Prediction Dashboard")
    st.caption("AI-Powered Real Estate Price Prediction System")

    st.divider()

    # -------------------------------------------------------
    # Hero Section
    # -------------------------------------------------------

    left, right = st.columns([2.3, 1])

    with left:

        st.subheader("Welcome")

        st.write("""
Welcome to the **House Price Prediction Dashboard**.

This application uses Machine Learning to estimate residential property prices
based on important housing features.

Using this dashboard you can:

- Predict house prices
- Explore the housing dataset
- Analyze housing trends
- Understand important features
- View model performance
- Generate business insights
""")

    with right:

        st.success("✅ Model Ready")

        st.metric("Dataset Records", len(df))
        st.metric("Input Features", df.shape[1] - 1)
        st.metric("Target", "Price")

    st.divider()

    # -------------------------------------------------------
    # Dataset Statistics
    # -------------------------------------------------------

    st.subheader("📊 Dataset Statistics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Houses",
        f"{len(df):,}"
    )

    c2.metric(
        "Average Price",
        f"₹ {df[target_column].mean():,.0f}"
    )

    c3.metric(
        "Maximum Price",
        f"₹ {df[target_column].max():,.0f}"
    )

    c4.metric(
        "Minimum Price",
        f"₹ {df[target_column].min():,.0f}"
    )

    st.divider()

    # -------------------------------------------------------
    # Dataset Information
    # -------------------------------------------------------

    st.subheader("📋 Dataset Information")

    col1, col2 = st.columns(2)

    with col1:

        st.write(f"**Rows :** {df.shape[0]}")
        st.write(f"**Columns :** {df.shape[1]}")
        st.write(
            f"**Numeric Columns :** {df.select_dtypes(include='number').shape[1]}"
        )

    with col2:

        st.write(
            f"**Missing Values :** {int(df.isnull().sum().sum())}"
        )

        st.write(
            f"**Duplicate Rows :** {int(df.duplicated().sum())}"
        )

    st.divider()

    # -------------------------------------------------------
    # Machine Learning Workflow
    # -------------------------------------------------------

    st.subheader("⚙ Machine Learning Workflow")
    st.markdown("""
1️⃣ Data Collection ⬇️

2️⃣ Data Cleaning ⬇️

3️⃣ Feature Engineering ⬇️

4️⃣ Model Training ⬇️

5️⃣ Model Evaluation ⬇️

6️⃣ House Price Prediction
""")
    st.divider()

    # -------------------------------------------------------
    # Technology Stack
    # -------------------------------------------------------

    st.subheader("💻 Technology Stack")
    t1, t2, t3 = st.columns(3)
    with t1:
        st.info("""
### Programming
- Python
- Pandas
- NumPy
""")
    with t2:
        st.info("""
### Machine Learning
- Scikit-Learn
- Regression
- Pickle
""")
    with t3:
        st.info("""
### Dashboard
- Streamlit
- Plotly
- Matplotlib
""")
    st.divider()

    # -------------------------------------------------------
    # Dataset Preview
    # -------------------------------------------------------

    st.subheader("📄 Dataset Preview")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    # -------------------------------------------------------
    # Statistical Summary
    # -------------------------------------------------------

    st.subheader("📈 Statistical Summary")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    st.divider()

    # -------------------------------------------------------
    # Features
    # -------------------------------------------------------

    st.subheader("✨ Dashboard Features")

    left, right = st.columns(2)

    with left:

        st.success("House Price Prediction")
        st.success("Interactive Dashboard")
        st.success("Analytics Dashboard")
        st.success("Business Insights")

    with right:

        st.success("Model Performance")
        st.success("Professional UI")
        st.success("Responsive Design")
        st.success("Download Reports")

    st.divider()

    # -------------------------------------------------------
    # Footer
    # -------------------------------------------------------

    st.caption(
        "© 2026 House Price Prediction Dashboard | Streamlit • Scikit-Learn • Plotly"
    )
