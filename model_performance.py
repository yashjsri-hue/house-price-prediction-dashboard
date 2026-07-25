# ==========================================================
# model_performance.py
# ==========================================================

import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)


def show_model_performance(model, df):

    st.title("📈 Model Performance")
    st.caption("Evaluate the trained Machine Learning model.")

    st.divider()

    # ---------------------------------------------------
    # Prepare Data
    # ---------------------------------------------------

    X = df.copy()

    # Target column
    y = X.pop("price")

    # Convert Date into model features
    if "Date" in X.columns:
        dates = pd.to_datetime(X["Date"])
        X["Sale_Year"] = dates.dt.year
        X["Sale_Month"] = dates.dt.month
        X["Sale_Day"] = dates.dt.day
        X.drop(columns=["Date"], inplace=True)

    # Ensure all required model features exist
    for feature in model.feature_names_in_:
        if feature not in X.columns:
            X[feature] = 0

    # Match the exact feature order expected by the model
    X = X.loc[:, model.feature_names_in_]

    # Predict
    y_pred = model.predict(X)

    # ---------------------------------------------------
    # Metrics
    # ---------------------------------------------------

    r2 = r2_score(y, y_pred)
    mae = mean_absolute_error(y, y_pred)
    mse = mean_squared_error(y, y_pred)
    rmse = mse ** 0.5

    st.subheader("📊 Evaluation Metrics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("R² Score", f"{r2:.3f}")
    c2.metric("MAE", f"{mae:,.0f}")
    c3.metric("MSE", f"{mse:,.0f}")
    c4.metric("RMSE", f"{rmse:,.0f}")

    st.divider()

    # ---------------------------------------------------
    # Actual vs Predicted
    # ---------------------------------------------------

    st.subheader("📈 Actual vs Predicted")

    comparison = pd.DataFrame({
        "Actual Price": y,
        "Predicted Price": y_pred
    })

    fig = px.scatter(
        comparison,
        x="Actual Price",
        y="Predicted Price",
        title="Actual vs Predicted Price",
        opacity=0.6
    )

    fig.add_shape(
        type="line",
        x0=comparison["Actual Price"].min(),
        y0=comparison["Actual Price"].min(),
        x1=comparison["Actual Price"].max(),
        y1=comparison["Actual Price"].max(),
        line=dict(color="red", dash="dash")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # Residual Analysis
    # ---------------------------------------------------

    st.subheader("📉 Residual Distribution")

    comparison["Residual"] = (
        comparison["Actual Price"]
        - comparison["Predicted Price"]
    )

    fig = px.histogram(
        comparison,
        x="Residual",
        nbins=40,
        title="Residual Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------------------------------------------
    # Feature Importance
    # ---------------------------------------------------

    if hasattr(model, "feature_importances_"):

        st.subheader("⭐ Feature Importance")

        importance = pd.DataFrame({
            "Feature": model.feature_names_in_,
            "Importance": model.feature_importances_
        })

        importance = importance.sort_values(
            by="Importance",
            ascending=False
        )

        fig = px.bar(
            importance,
            x="Importance",
            y="Feature",
            orientation="h",
            color="Importance"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Feature importance is not available for this model.")

    st.divider()

    # ---------------------------------------------------
    # Model Summary
    # ---------------------------------------------------

    st.subheader("📝 Model Summary")

    st.success(f"✔ Model Type: {type(model).__name__}")
    st.success(f"✔ Input Features: {len(model.feature_names_in_)}")
    st.success(f"✔ Dataset Records: {len(df):,}")

    st.info(
        """
The model predicts residential property prices using 24 housing
features. Evaluation metrics and prediction plots indicate how
closely the model estimates actual market prices.
"""
    )
