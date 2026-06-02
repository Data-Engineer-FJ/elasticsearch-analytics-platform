from pydantic import BaseModel


class KPIResponse(BaseModel):
    total_customers: int
    total_transactions: int
    average_transaction_amount: float
    total_transaction_amount: float


class CustomerResponse(BaseModel):
    customer_id: int
    full_name: str
    email: str
    city: str
    segment: str


class CityAggregationResponse(BaseModel):
    city: str
    customers: int


class ChannelAggregationResponse(BaseModel):
    channel: str
    transactions: int


class StatusAggregationResponse(BaseModel):
    status: str
    transactions: int


class TopCustomerResponse(BaseModel):
    customer_id: int
    total_amount: float


class DailyVolumeResponse(BaseModel):
    date: str
    transactions: int


class MonthlyRevenueResponse(BaseModel):
    month: str
    revenue: float
