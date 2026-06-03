# Sales Analytics Dashboard

An end-to-end sales analytics dashboard built with Python, SQLite, and Streamlit.

## Features
- Monthly Revenue with MoM change %
- Monthly Churn Rate
- Cohort Retention Matrix
- Customer Lifetime Value (LTV) by product

## Setup

1. Clone the repo
2. Create a virtual environment and activate it
3. Install dependencies: pip install -r requirements.txt
4. Seed the database: python src/generate_data.py
5. Run the dashboard: streamlit run app.py

## Tech Stack
- Python 3.13
- SQLite + SQLAlchemy
- Pandas
- Plotly
- Streamlit