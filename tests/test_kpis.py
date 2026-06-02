from tests.conftest import client


def test_get_kpis():

    response = client.get("/kpis/")

    assert response.status_code == 200

    data = response.json()

    assert "total_customers" in data
    assert "total_transactions" in data
    assert "average_transaction_amount" in data
    assert "total_transaction_amount" in data

    assert isinstance(
        data["total_customers"],
        int
    )

    assert isinstance(
        data["total_transactions"],
        int
    )