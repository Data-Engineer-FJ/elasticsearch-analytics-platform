from tests.conftest import client


def test_transactions_by_channel():

    response = client.get(
        "/transactions/by-channel"
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )


def test_transactions_by_status():

    response = client.get(
        "/transactions/by-status"
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )


def test_daily_volume():

    response = client.get(
        "/transactions/daily-volume"
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )


def test_monthly_revenue():

    response = client.get(
        "/transactions/monthly-revenue"
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )


def test_top_customers():

    response = client.get(
        "/transactions/top-customers"
    )

    assert response.status_code == 200

    assert isinstance(
        response.json(),
        list
    )