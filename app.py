import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import streamlit as st
import plotly.express as px
from database import get_engine
from generate_data import seed_database
from metrics import load_orders, mom_revenue, churn_rate, cohort_retention, ltv

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# Seed the database if it doesn't exist
db_path = os.path.join(os.path.dirname(__file__), "data", "sales.db")
if not os.path.exists(db_path):
    seed_database()

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Analytics Dashboard")

df = load_orders()

# --- MoM Revenue ---
st.subheader("Monthly Revenue")
mom = mom_revenue(df)
fig1 = px.bar(mom, x="month", y="revenue", text="mom_change_pct",
              labels={"revenue": "Revenue ($)", "month": "Month"},
              title="Monthly Revenue with MoM Change %")
fig1.update_traces(texttemplate="%{text}%", textposition="outside")
st.plotly_chart(fig1, use_container_width=True)

# --- Churn Rate ---
st.subheader("Monthly Churn Rate")
churn = churn_rate(df)
fig2 = px.line(churn, x="month", y="churn_rate",
               labels={"churn_rate": "Churn Rate (%)", "month": "Month"},
               title="Monthly Churn Rate")
st.plotly_chart(fig2, use_container_width=True)

# --- Cohort Retention ---
st.subheader("Cohort Retention Matrix")
retention = cohort_retention(df)
st.dataframe(retention.style.background_gradient(cmap="Blues"), use_container_width=True)

# --- LTV ---
st.subheader("Customer Lifetime Value")
avg_ltv, ltv_product = ltv(df)
st.metric("Average Customer LTV", f"${avg_ltv}")
fig3 = px.bar(ltv_product, x="product", y="ltv",
              title="LTV by Product",
              labels={"ltv": "LTV ($)", "product": "Product"})
st.plotly_chart(fig3, use_container_width=True)