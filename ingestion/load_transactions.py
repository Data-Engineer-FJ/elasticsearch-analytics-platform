import time

import pandas as pd
from elasticsearch import helpers

from config.settings import (TRANSACTIONS_CHUNK_SIZE, TRANSACTIONS_FILE,
                             TRANSACTIONS_INDEX, get_elasticsearch_client)
from utils.transformations import (normalize_date_column, print_dataset_info,
                                   replace_null_values)

es = get_elasticsearch_client()


def load_transactions():

    start_time = time.time()

    print("\nLoading transactions dataset...")

    # Read CSV
    df = pd.read_csv(TRANSACTIONS_FILE)

    # Data Cleaning
    df = replace_null_values(df)

    # Date Standardization
    df = normalize_date_column(df, "transaction_date", "%Y-%m-%dT%H:%M:%S")

    # Dataset Information
    print_dataset_info(df, "TRANSACTIONS")

    # Prepare Bulk Actions
    actions = [
        {"_index": TRANSACTIONS_INDEX, "_source": row.to_dict()}
        for _, row in df.iterrows()
    ]

    try:

        success, errors = helpers.bulk(
            es, actions, chunk_size=TRANSACTIONS_CHUNK_SIZE, stats_only=True
        )

        elapsed = round(time.time() - start_time, 2)

        print("\nLOAD SUMMARY")
        print("-" * 60)
        print(f"Indexed : {success:,}")
        print(f"Errors  : {errors:,}")
        print(f"Time    : {elapsed}s")

    except Exception as e:

        print("\nBULK LOAD ERROR")
        print("-" * 60)
        print(str(e))

        raise


if __name__ == "__main__":
    load_transactions()
