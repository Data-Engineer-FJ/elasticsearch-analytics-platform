import random
from pathlib import Path

import pandas as pd
from faker import Faker

fake = Faker("es_ES")

BASE_PATH = Path("data/raw")

BASE_PATH.mkdir(parents=True, exist_ok=True)

CUSTOMERS_FILE = BASE_PATH / "customers.csv"
TRANSACTIONS_FILE = BASE_PATH / "transactions.csv"

NUM_CUSTOMERS = 10000
NUM_TRANSACTIONS = 100000

segments = ["PREMIUM", "BUSINESS", "RETAIL"]

cities = ["Lima", "Arequipa", "Cusco", "Trujillo", "Piura", "Chiclayo"]

channels = ["APP", "WEB", "ATM", "POS"]

statuses = ["SUCCESS", "PENDING", "FAILED"]

print("Generando clientes...")

customers = []

for customer_id in range(1, NUM_CUSTOMERS + 1):

    customers.append(
        {
            "customer_id": customer_id,
            "full_name": fake.name(),
            "email": fake.email(),
            "city": random.choice(cities),
            "segment": random.choice(segments),
            "registration_date": fake.date_between(start_date="-5y", end_date="today"),
        }
    )

pd.DataFrame(customers).to_csv(CUSTOMERS_FILE, index=False)

print("Clientes generados")

print("Generando transacciones...")

transactions = []

for transaction_id in range(1, NUM_TRANSACTIONS + 1):

    transactions.append(
        {
            "transaction_id": transaction_id,
            "customer_id": random.randint(1, NUM_CUSTOMERS),
            "amount": round(random.uniform(10, 25000), 2),
            "channel": random.choice(channels),
            "status": random.choice(statuses),
            "transaction_date": fake.date_time_between(
                start_date="-2y", end_date="now"
            ),
        }
    )

pd.DataFrame(transactions).to_csv(TRANSACTIONS_FILE, index=False)

print("Transacciones generadas")
print("Proceso finalizado")
