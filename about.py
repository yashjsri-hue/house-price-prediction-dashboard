# ==========================================================
# about.py
# House Price Prediction Dashboard
# ==========================================================

import streamlit as st


def show_about():

    st.title("ℹ️ About")
    st.caption("House Price Prediction Dashboard")

    st.divider()

    # -------------------------------------------------------
    # Project Overview
    # -------------------------------------------------------

    st.header("🏠 Project Overview")

    st.write("""
The **House Price Prediction Dashboard** is a Machine Learning application
developed using **Python** and **Streamlit**.

The dashboard predicts residential property prices based on important
housing features while also providing interactive analytics,
business insights, and model performance evaluation.
""")

    st.divider()

    # -------------------------------------------------------
    # Objectives
    # -------------------------------------------------------

    st.header("🎯 Objectives")

    st.markdown("""
- Predict house prices using Machine Learning
- Analyze housing market trends
- Visualize important housing features
- Support business decision making
- Build an interactive dashboard
""")

    st.divider()

    # -------------------------------------------------------
    # Dataset
    # -------------------------------------------------------

    st.header("📂 Dataset")

    st.write("""
The dataset contains information about residential properties including:

- Bedrooms
- Bathrooms
- Living Area
- Lot Area
- Floors
- Waterfront
- Views
- House Grade
- Built Year
- Renovation Year
- Postal Code
- Latitude & Longitude
- Schools Nearby
- Distance From Airport
- Sale Date
- House Price (Target)
""")

    st.divider()

    # -------------------------------------------------------
    # Machine Learning Workflow
    # -------------------------------------------------------

    st.header("🤖 Machine Learning Workflow")

    st.markdown("""
1. Data Collection

2. Data Cleaning

3. Feature Engineering

4. Model Training

5. Model Evaluation

6. House Price Prediction

7. Dashboard Deployment
""")

    st.divider()

    # -------------------------------------------------------
    # Technologies
    # -------------------------------------------------------

    st.header("🛠️ Technologies Used")

    col1, col2 = st.columns(2)

    with col1:

        st.success("Python")
        st.success("Pandas")
        st.success("NumPy")
        st.success("Scikit-Learn")

    with col2:

        st.success("Streamlit")
        st.success("Plotly")
        st.success("Matplotlib")
        st.success("Pickle / Joblib")

    st.divider()

    # -------------------------------------------------------
    # Dashboard Modules
    # -------------------------------------------------------

    st.header("📊 Dashboard Modules")

    st.info("""
🏠 Home

🔮 Predict Price

📊 Analytics

💼 Business Insights

📈 Model Performance

ℹ️ About
""")

    st.divider()

    # -------------------------------------------------------
    # Future Enhancements
    # -------------------------------------------------------

    st.header("🚀 Future Enhancements")

    st.markdown("""
- Deep Learning Models

- Live Property Data

- Interactive Maps

- Price Trend Forecasting

- User Authentication

- PDF Report Generation

- Cloud Deployment
""")

    st.divider()

    # -------------------------------------------------------
    # Developer
    # -------------------------------------------------------

    st.header("👨‍💻 Developer")

    st.write("""
**Project:** House Price Prediction Dashboard

**Domain:** Data Science & Machine Learning

**Framework:** Streamlit

**Language:** Python
""")

    st.divider()

    st.caption(
        "© 2026 House Price Prediction Dashboard | Built using Python, Streamlit & Scikit-Learn"
    )
