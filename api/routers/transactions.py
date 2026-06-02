from typing import List

from fastapi import APIRouter

from api.schemas import (ChannelAggregationResponse, DailyVolumeResponse,
                         MonthlyRevenueResponse, StatusAggregationResponse,
                         TopCustomerResponse)
from api.services import (daily_transaction_volume, monthly_revenue,
                          top_customers, transactions_by_channel,
                          transactions_by_status)

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.get("/by-channel", response_model=List[ChannelAggregationResponse])
def get_transactions_by_channel():

    return transactions_by_channel()


@router.get("/top-customers", response_model=List[TopCustomerResponse])
def get_top_customers():

    return top_customers()


@router.get("/by-status", response_model=List[StatusAggregationResponse])
def get_transactions_by_status():

    return transactions_by_status()


@router.get("/daily-volume", response_model=List[DailyVolumeResponse])
def get_daily_transaction_volume():

    return daily_transaction_volume()


@router.get("/monthly-revenue", response_model=List[MonthlyRevenueResponse])
def get_monthly_revenue():

    return monthly_revenue()
