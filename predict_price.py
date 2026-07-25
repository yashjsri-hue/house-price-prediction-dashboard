# ==========================================================
# predict_price.py
# House Price Prediction Page
# ==========================================================

import streamlit as st
import pandas as pd
from datetime import date


def show_predict_page(model, df):
    st.title("🔮 Predict House Price")
    st.caption("Enter the property details to estimate its market price.")

    st.divider()

    col1, col2 = st.columns(2)

    # -------------------------------
    # Left Column
    # -------------------------------
    with col1:

        bedrooms = st.number_input(
            "Bedrooms",
            min_value=1,
            max_value=10,
            value=3
        )

        bathrooms = st.number_input(
            "Bathrooms",
            min_value=1,
            max_value=10,
            value=2
        )

        living_area = st.number_input(
            "Living Area (sq ft)",
            min_value=300,
            value=1800
        )

        lot_area = st.number_input(
            "Lot Area (sq ft)",
            min_value=500,
            value=5000
        )

        floors = st.selectbox(
            "Floors",
            sorted(df["floors"].unique())
        )

        waterfront = st.selectbox(
            "Waterfront",
            sorted(df["waterfront"].unique())
        )

        views = st.slider(
            "Views",
            0,
            4,
            1
        )

        condition = st.slider(
            "Condition",
            1,
            5,
            3
        )

        house_grade = st.slider(
            "House Grade",
            1,
            13,
            7
        )

    # -------------------------------
    # Right Column
    # -------------------------------
    with col2:

        house_area_excl_basement = st.number_input(
            "House Area (Excl. Basement)",
            min_value=300,
            value=1500
        )

        basement_area = st.number_input(
            "Basement Area",
            min_value=0,
            value=300
        )

        built_year = st.number_input(
            "Built Year",
            min_value=1900,
            max_value=2050,
            value=2005
        )

        renovation_year = st.number_input(
            "Renovation Year",
            min_value=0,
            max_value=2050,
            value=0
        )

        postal_code = st.selectbox(
            "Postal Code",
            sorted(df["postal_code"].unique())
        )

        latitude = st.number_input(
            "Latitude",
            value=float(df["latitude"].mean()),
            format="%.6f"
        )

        longitude = st.number_input(
            "Longitude",
            value=float(df["longitude"].mean()),
            format="%.6f"
        )

        living_area_renov = st.number_input(
            "Living Area After Renovation",
            min_value=300,
            value=1800
        )

        lot_area_renov = st.number_input(
            "Lot Area After Renovation",
            min_value=500,
            value=5000
        )

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        schools_nearby = st.number_input(
            "Schools Nearby",
            min_value=0,
            value=2
        )

    with c2:
        distance_from_airport = st.number_input(
            "Distance From Airport (km)",
            min_value=0.0,
            value=15.0
        )

    with c3:
        renovated = st.selectbox(
            "Renovated",
            sorted(df["renovated"].unique())
        )

    st.divider()

    purchase_date = st.date_input(
        "Sale Date",
        value=date.today()
    )

    sale_year = purchase_date.year
    sale_month = purchase_date.month
    sale_day = purchase_date.day

    st.divider()

    if st.button("🔮 Predict Price", use_container_width=True):

        input_df = pd.DataFrame([{

            "bedrooms": bedrooms,
            "bathrooms": bathrooms,
            "living_area": living_area,
            "lot_area": lot_area,
            "floors": floors,
            "waterfront": waterfront,
            "views": views,
            "condition": condition,
            "house_grade": house_grade,
            "house_area_excl_basement": house_area_excl_basement,
            "basement_area": basement_area,
            "built_year": built_year,
            "renovation_year": renovation_year,
            "postal_code": postal_code,
            "latitude": latitude,
            "longitude": longitude,
            "living_area_renov": living_area_renov,
            "lot_area_renov": lot_area_renov,
            "schools_nearby": schools_nearby,
            "distance_from_airport": distance_from_airport,
            "renovated": renovated,
            "Sale_Year": sale_year,
            "Sale_Month": sale_month,
            "Sale_Day": sale_day

        }])

        prediction = model.predict(input_df)[0]

        st.success("Prediction Completed Successfully!")

        st.metric(
            "Estimated House Price",
            f"₹ {prediction:,.0f}"
        )
