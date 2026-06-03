import pandas as pd
from database import get_engine

engine = get_engine()

def load_orders():
    query = """
        SELECT 
            o.order_id,
            o.customer_id,
            o.product,
            o.amount,
            o.status,
            o.created_at,
            c.country
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        WHERE o.status = 'completed'
    """
    df = pd.read_sql(query, engine, parse_dates=["created_at"])
    df["month"] = df["created_at"].dt.to_period("M")
    return df

def mom_revenue(df):
    monthly = df.groupby("month")["amount"].sum().reset_index()
    monthly.columns = ["month", "revenue"]
    monthly["prev_revenue"] = monthly["revenue"].shift(1)
    monthly["mom_change_pct"] = ((monthly["revenue"] - monthly["prev_revenue"]) / monthly["prev_revenue"] * 100).round(2)
    monthly["month"] = monthly["month"].astype(str)
    return monthly

def churn_rate(df):
    monthly_customers = df.groupby("month")["customer_id"].apply(set)
    months = monthly_customers.index.tolist()

    rows = []
    for i in range(1, len(months)):
        prev = monthly_customers[months[i - 1]]
        curr = monthly_customers[months[i]]
        churned = len(prev - curr)
        rate = round(churned / len(prev) * 100, 2) if prev else 0
        rows.append({"month": str(months[i]), "churn_rate": rate})

    return pd.DataFrame(rows)

def cohort_retention(df):
    df = df.copy()
    df["cohort"] = df.groupby("customer_id")["month"].transform("min")
    df["period"] = (df["month"] - df["cohort"]).apply(lambda x: x.n)

    cohort_size = df.groupby("cohort")["customer_id"].nunique()
    retention = df.groupby(["cohort", "period"])["customer_id"].nunique().unstack()
    retention = retention.divide(cohort_size, axis=0).round(3) * 100
    retention.index = retention.index.astype(str)
    retention.columns = [f"Month {c}" for c in retention.columns]
    return retention

def ltv(df):
    customer_revenue = df.groupby("customer_id")["amount"].sum()
    avg_ltv = round(customer_revenue.mean(), 2)
    ltv_by_product = df.groupby("product")["amount"].sum() / df.groupby("product")["customer_id"].nunique()
    ltv_by_product = ltv_by_product.round(2).reset_index()
    ltv_by_product.columns = ["product", "ltv"]
    return avg_ltv, ltv_by_product