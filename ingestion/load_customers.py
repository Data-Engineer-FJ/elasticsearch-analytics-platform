import time

import pandas as pd
from elasticsearch import helpers

from config.settings import (CUSTOMERS_CHUNK_SIZE, CUSTOMERS_FILE,
                             CUSTOMERS_INDEX, get_elasticsearch_client)
from utils.transformations import (normalize_date_column, print_dataset_info,
                                   replace_null_values)

es = get_elasticsearch_client()


def load_customers():

    start_time = time.time()

    df = pd.read_csv(CUSTOMERS_FILE)

    df = replace_null_values(df)

    df = normalize_date_column(df, "registration_date", "%Y-%m-%d")

    print_dataset_info(df, "CUSTOMERS")

    actions = [
        {"_index": CUSTOMERS_INDEX, "_source": row.to_dict()}
        for _, row in df.iterrows()
    ]

    try:

        success, errors = helpers.bulk(
            es, actions, chunk_size=CUSTOMERS_CHUNK_SIZE, stats_only=True
        )

        elapsed = round(time.time() - start_time, 2)

        print("\nLOAD SUMMARY")
        print("-" * 60)
        print(f"Indexed : {success:,}")
        print(f"Errors  : {errors:,}")
        print(f"Time    : {elapsed}s")

    except Exception as e:

        print(f"Bulk Error: {e}")

        raise


if __name__ == "__main__":
    load_customers()
