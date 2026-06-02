from elasticsearch import Elasticsearch

ELASTICSEARCH_URL = "http://localhost:9200"

CUSTOMERS_INDEX = "customers"
TRANSACTIONS_INDEX = "transactions"

# Ajustado a tu estructura actual
CUSTOMERS_FILE = "data/raw/customers.csv"
TRANSACTIONS_FILE = "data/raw/transactions.csv"

CUSTOMERS_CHUNK_SIZE = 1000
TRANSACTIONS_CHUNK_SIZE = 2000


def get_elasticsearch_client():
    return Elasticsearch(ELASTICSEARCH_URL, request_timeout=60)
