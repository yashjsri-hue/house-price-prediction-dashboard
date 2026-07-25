# ==========================================================
# Project : House Price Prediction
# Step 4 : Model Building and Training
# File Name : model_training.py
# ==========================================================

# Import Libraries
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ==========================================================
# Step 1 : Load Processed Dataset
# ==========================================================

try:
    df = pd.read_csv("processed_house_price_data.csv")
    print("Dataset Loaded Successfully.")
except FileNotFoundError:
    print("Error: 'processed_house_price_data.csv' not found.")
    exit()

print("Dataset Shape :", df.shape)

# ==========================================================
# Step 2 : Data Preparation
# ==========================================================

# Convert Date column into numeric features
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Remove rows with invalid dates (if any)
    df = df.dropna(subset=["Date"])

    # Extract useful information
    df["Sale_Year"] = df["Date"].dt.year
    df["Sale_Month"] = df["Date"].dt.month
    df["Sale_Day"] = df["Date"].dt.day

    # Drop original Date column
    df.drop("Date", axis=1, inplace=True)

# Ensure target column exists
if "price" not in df.columns:
    print("Error: Target column 'price' not found.")
    exit()

# Remove any remaining non-numeric columns
non_numeric = df.select_dtypes(exclude=["number"]).columns

if len(non_numeric) > 0:
    print("Removing Non-Numeric Columns:", list(non_numeric))
    df.drop(columns=non_numeric, inplace=True)

# ==========================================================
# Step 3 : Select Features and Target
# ==========================================================

X = df.drop("price", axis=1)
y = df["price"]

print("\nNumber of Features :", X.shape[1])
print("Features Shape :", X.shape)
print("Target Shape :", y.shape)

# ==========================================================
# Step 4 : Split Dataset
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Samples :", X_train.shape[0])
print("Testing Samples  :", X_test.shape[0])

# ==========================================================
# Step 5 : Create and Train Model
# ==========================================================

model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel Training Completed Successfully.")

# ==========================================================
# Step 6 : Save Trained Model
# ==========================================================

joblib.dump(model, "house_price_model.pkl")

print("Trained Model Saved Successfully.")
print("Saved File : house_price_model.pkl")

# ==========================================================
# Step 7 : Display Model Details
# ==========================================================

print("\nIntercept:")
print(model.intercept_)

coefficients = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_
})

print("\nFeature Coefficients:")
print(coefficients)

# ==========================================================
# Step 8 : Verify Data
# ==========================================================

print("\nRemaining Data Types:")
print(X.dtypes)

print("\nNon-Numeric Columns Remaining:")
print(X.select_dtypes(exclude=["number"]).columns.tolist())

print("\n===================================================")
print("House Price Prediction Model Built Successfully")
print("Model File : house_price_model.pkl")
print("Step 4 Completed Successfully")
print("===================================================")
