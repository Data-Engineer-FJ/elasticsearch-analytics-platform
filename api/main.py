from fastapi import FastAPI

from api.routers.customers import router as customers_router
from api.routers.kpis import router as kpis_router
from api.routers.transactions import router as transactions_router

app = FastAPI(title="Elasticsearch Analytics Platform", version="1.0.0")

app.include_router(kpis_router)

app.include_router(customers_router)

app.include_router(transactions_router)


@app.get("/")
def health_check():

    return {"status": "running"}
