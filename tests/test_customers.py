from tests.conftest import client


def test_search_customer():

    response = client.get(
        "/customers/search",
        params={
            "name": "a"
        }
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )


def test_customers_by_city():

    response = client.get(
        "/customers/by-city"
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )