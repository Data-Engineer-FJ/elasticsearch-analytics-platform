from config.settings import (CUSTOMERS_INDEX, TRANSACTIONS_INDEX,
                             get_elasticsearch_client)

es = get_elasticsearch_client()


# =========================
# KPI SERVICES
# =========================


def get_total_customers():

    response = es.count(index=CUSTOMERS_INDEX)

    return response["count"]


def get_total_transactions():

    response = es.count(index=TRANSACTIONS_INDEX)

    return response["count"]


def get_average_transaction_amount():

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={"avg_amount": {"avg": {"field": "amount"}}},
    )

    value = response["aggregations"]["avg_amount"]["value"]

    return round(value, 2) if value else 0


def get_total_transaction_amount():

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={"total_amount": {"sum": {"field": "amount"}}},
    )

    value = response["aggregations"]["total_amount"]["value"]

    return round(value, 2) if value else 0


# =========================
# CUSTOMER SEARCH
# =========================


def search_customers_by_name(name: str):

    response = es.search(
        index=CUSTOMERS_INDEX,
        query={"match": {"full_name": {"query": name, "fuzziness": "AUTO"}}},
        size=20,
    )

    results = []

    for hit in response["hits"]["hits"]:

        customer = hit["_source"]

        results.append(
            {
                "customer_id": customer["customer_id"],
                "full_name": customer["full_name"],
                "email": customer["email"],
                "city": customer["city"],
                "segment": customer["segment"],
            }
        )

    return results


def customers_by_city():

    response = es.search(
        index=CUSTOMERS_INDEX,
        size=0,
        aggs={"cities": {"terms": {"field": "city", "size": 20}}},
    )

    results = []

    for bucket in response["aggregations"]["cities"]["buckets"]:

        results.append({"city": bucket["key"], "customers": bucket["doc_count"]})

    return results


def transactions_by_channel():

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={"channels": {"terms": {"field": "channel", "size": 10}}},
    )

    results = []

    for bucket in response["aggregations"]["channels"]["buckets"]:

        results.append({"channel": bucket["key"], "transactions": bucket["doc_count"]})

    return results


def top_customers(limit: int = 10):

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={
            "top_customers": {
                "terms": {
                    "field": "customer_id",
                    "size": limit,
                    "order": {"total_spent": "desc"},
                },
                "aggs": {"total_spent": {"sum": {"field": "amount"}}},
            }
        },
    )

    results = []

    for bucket in response["aggregations"]["top_customers"]["buckets"]:

        results.append(
            {
                "customer_id": bucket["key"],
                "total_amount": round(bucket["total_spent"]["value"], 2),
            }
        )

    return results


def transactions_by_status():

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={"statuses": {"terms": {"field": "status", "size": 10}}},
    )

    results = []

    for bucket in response["aggregations"]["statuses"]["buckets"]:

        results.append({"status": bucket["key"], "transactions": bucket["doc_count"]})

    return results


def daily_transaction_volume():

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={
            "daily_volume": {
                "date_histogram": {
                    "field": "transaction_date",
                    "calendar_interval": "day",
                }
            }
        },
    )

    results = []

    for bucket in response["aggregations"]["daily_volume"]["buckets"]:

        results.append(
            {"date": bucket["key_as_string"], "transactions": bucket["doc_count"]}
        )

    return results


def monthly_revenue():

    response = es.search(
        index=TRANSACTIONS_INDEX,
        size=0,
        aggs={
            "monthly_revenue": {
                "date_histogram": {
                    "field": "transaction_date",
                    "calendar_interval": "month",
                },
                "aggs": {"revenue": {"sum": {"field": "amount"}}},
            }
        },
    )

    results = []

    for bucket in response["aggregations"]["monthly_revenue"]["buckets"]:

        results.append(
            {
                "month": bucket["key_as_string"],
                "revenue": round(bucket["revenue"]["value"], 2),
            }
        )

    return results
