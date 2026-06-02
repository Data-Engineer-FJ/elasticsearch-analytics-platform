# scripts/create_samples.py

import pandas as pd

customers = pd.read_csv("data/raw/customers.csv")
transactions = pd.read_csv("data/raw/transactions.csv")

customers.head(100).to_csv(
    "data/samples/customers_sample.csv",
    index=False
)

transactions.head(100).to_csv(
    "data/samples/transactions_sample.csv",
    index=False
)

print("Samples creados")