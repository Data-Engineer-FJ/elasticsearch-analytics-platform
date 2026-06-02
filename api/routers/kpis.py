from fastapi import APIRouter

from api.schemas import KPIResponse
from api.services import (get_average_transaction_amount, get_total_customers,
                          get_total_transaction_amount, get_total_transactions)

router = APIRouter(prefix="/kpis", tags=["KPIs"])


@router.get("/", response_model=KPIResponse)
def get_kpis():

    return {
        "total_customers": get_total_customers(),
        "total_transactions": get_total_transactions(),
        "average_transaction_amount": get_average_transaction_amount(),
        "total_transaction_amount": get_total_transaction_amount(),
    }
