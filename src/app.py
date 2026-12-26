import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

st.set_page_config(page_title="Demand Forecasting Dashboard", layout="wide")

@st.cache_data
def load_data():
    sales = pd.read_csv("data/processed/test_predictions.csv", parse_dates=["date"])
    payments = pd.read_csv("data/raw/payments.csv", parse_dates=["date"])
    products = pd.read_csv("data/raw/products.csv")
    return sales, payments, products

sales, payments, products = load_data()

st.title("🛒 Retail Demand Forecasting & Supply Chain Dashboard")
st.markdown("Project: HOFER-style retail chain | Model: Random Forest | Test period: Oct–Dec 2024")

# ---------- KPI Cards ----------
col1, col2, col3, col4 = st.columns(4)
mae = np.mean(np.abs(sales["units_sold"] - sales["predicted"]))
mape = np.mean(np.abs((sales["units_sold"] - sales["predicted"]) / sales["units_sold"].replace(0, np.nan))) * 100
total_actual = sales["units_sold"].sum()
total_pred = sales["predicted"].sum()

col1.metric("Test MAE", f"{mae:.2f}")
col2.metric("Test MAPE", f"{mape:.2f}%")
col3.metric("Actual Units", f"{int(total_actual):,}")
col4.metric("Predicted Units", f"{int(total_pred):,}")

st.divider()

# ---------- Sales by Category ----------
st.subheader("📊 Actual vs Predicted by Category")
cat = sales.groupby("category")[["units_sold", "predicted"]].sum().sort_values("units_sold", ascending=False)
st.bar_chart(cat)

# ---------- Sales by Weekday ----------
st.subheader("📅 Sales by Weekday")
weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
wd = sales.groupby("weekday")[["units_sold", "predicted"]].sum().reindex(weekday_order)
st.bar_chart(wd)

# ---------- Payment methods ----------
st.subheader("💳 Payment Method Share")
pay_share = payments.groupby("payment_method")["units_sold"].sum()
st.bar_chart(pay_share)

# ---------- Temperature effect ----------
st.subheader("🌡️ Temperature vs Units Sold (Beverages)")
beverages = sales[sales["category"] == "Beverages"]
fig, ax = plt.subplots()
sns.scatterplot(data=beverages, x="temperature_c", y="units_sold", alpha=0.2, ax=ax)
st.pyplot(fig)

st.caption("Built by Mohammadreza Mirzaesmaeili | GitHub: github.com/miizanaaa")