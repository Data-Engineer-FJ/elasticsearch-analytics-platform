from config.settings import (CUSTOMERS_INDEX, TRANSACTIONS_INDEX,
                             get_elasticsearch_client)

es = get_elasticsearch_client()


def create_indexes():

    print("\nCreating Elasticsearch indexes...")

    try:

        # Delete existing indexes

        for index_name in [CUSTOMERS_INDEX, TRANSACTIONS_INDEX]:

            if es.indices.exists(index=index_name):

                es.indices.delete(index=index_name)

                print(f"Deleted: {index_name}")

        # --------------------------
        # Customers Index
        # --------------------------

        customers_mapping = {
            "properties": {
                "customer_id": {"type": "integer"},
                "full_name": {"type": "text"},
                "email": {"type": "keyword"},
                "city": {"type": "keyword"},
                "segment": {"type": "keyword"},
                "registration_date": {"type": "date"},
            }
        }

        es.indices.create(index=CUSTOMERS_INDEX, mappings=customers_mapping)

        print(f"Created: {CUSTOMERS_INDEX}")

        # --------------------------
        # Transactions Index
        # --------------------------

        transactions_mapping = {
            "properties": {
                "transaction_id": {"type": "integer"},
                "customer_id": {"type": "integer"},
                "amount": {"type": "double"},
                "channel": {"type": "keyword"},
                "status": {"type": "keyword"},
                "transaction_date": {"type": "date"},
            }
        }

        es.indices.create(index=TRANSACTIONS_INDEX, mappings=transactions_mapping)

        print(f"Created: {TRANSACTIONS_INDEX}")

        print("\nIndex creation completed successfully.")

    except Exception as e:

        print("\nINDEX CREATION ERROR")
        print("-" * 60)
        print(str(e))

        raise


if __name__ == "__main__":
    create_indexes()
