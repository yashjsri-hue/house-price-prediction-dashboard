"""
==========================================================
House Price Prediction Dashboard
Main Application (app.py)
==========================================================
"""

# ---------------------------------------------------------
# Import Dashboard Pages
# ---------------------------------------------------------

import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from home import show_home
from predict_price import show_predict_page
from analytics import show_analytics
from business_insights import show_business_insights
from model_performance import show_model_performance
from about import show_about

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="🏡 House Price Prediction Dashboard",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Project Paths
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "processed_house_price_data.csv"
MODEL_PATH = BASE_DIR / "house_price_model.pkl"

# ---------------------------------------------------------
# Load Dataset
# ---------------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

# ---------------------------------------------------------
# Load Model
# ---------------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

# ---------------------------------------------------------
# Load Shared Resources
# ---------------------------------------------------------

df = load_data()
model = load_model()

# ---------------------------------------------------------
# Detect Target Column
# ---------------------------------------------------------

possible_targets = [
    "price",
    "Price",
    "SalePrice",
    "sale_price",
    "target"
]

target_column = None

for col in possible_targets:
    if col in df.columns:
        target_column = col
        break

if target_column is None:
    st.error("Target column not found in dataset.")
    st.stop()

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------

st.sidebar.image(
    "https://img.icons8.com/color/480/home.png",
    width=90
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "",
    [
        "🏠 Home",
        "🔮 Predict Price",
        "📊 Analytics",
        "💼 Business Insights",
        "📈 Model Performance",
        "ℹ About"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("Machine Learning Model Loaded")

st.sidebar.info(f"Dataset Shape\n\n{df.shape[0]} rows\n{df.shape[1]} columns")

st.sidebar.markdown("---")

st.sidebar.caption("Developed using Streamlit")

# ---------------------------------------------------------
# Routing
# ---------------------------------------------------------

if page == "🏠 Home":
    show_home(df)

elif page == "🔮 Predict Price":
    show_predict_page(model, df)

elif page == "📊 Analytics":
    show_analytics(df)

elif page == "💼 Business Insights":
    show_business_insights(df)

elif page == "📈 Model Performance":
    show_model_performance(model, df)

elif page == "ℹ About":
    show_about()

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style='text-align:center;color:gray;font-size:15px;'>

    🏡 House Price Prediction Dashboard

    Built with ❤️ using Streamlit • Scikit-Learn • Pandas • Plotly

    </div>
    """,
    unsafe_allow_html=True
)
