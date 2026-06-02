from typing import List

from fastapi import APIRouter

from api.schemas import CityAggregationResponse, CustomerResponse
from api.services import customers_by_city, search_customers_by_name

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/search", response_model=List[CustomerResponse])
def search_customer(name: str):

    return search_customers_by_name(name)


@router.get("/by-city", response_model=List[CityAggregationResponse])
def get_customers_by_city():

    return customers_by_city()
