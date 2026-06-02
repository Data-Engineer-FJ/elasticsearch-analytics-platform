from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

print("Leyendo datasets...")

customers = pd.read_csv(RAW_PATH / "customers.csv")
transactions = pd.read_csv(RAW_PATH / "transactions.csv")

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)

# ==========================================
# Monthly Revenue
# ==========================================

monthly_revenue = (
    transactions
    .groupby(
        transactions["transaction_date"].dt.to_period("M")
    )["amount"]
    .sum()
    .reset_index()
)

monthly_revenue.columns = ["month", "revenue"]

monthly_revenue["month"] = monthly_revenue["month"].astype(str)

monthly_revenue.to_csv(
    PROCESSED_PATH / "monthly_revenue.csv",
    index=False
)

print("monthly_revenue.csv generado")

# ==========================================
# Customers By City
# ==========================================

customers_by_city = (
    customers
    .groupby("city")
    .size()
    .reset_index(name="total_customers")
)

customers_by_city.to_csv(
    PROCESSED_PATH / "customers_by_city.csv",
    index=False
)

print("customers_by_city.csv generado")

# ==========================================
# Channel Performance
# ==========================================

channel_performance = (
    transactions
    .groupby("channel")
    .agg(
        total_transactions=("transaction_id", "count"),
        total_revenue=("amount", "sum"),
        average_amount=("amount", "mean")
    )
    .reset_index()
)

channel_performance.to_csv(
    PROCESSED_PATH / "channel_performance.csv",
    index=False
)

print("channel_performance.csv generado")

print("Transformaciones finalizadas")