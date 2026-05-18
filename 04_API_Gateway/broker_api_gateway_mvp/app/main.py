from fastapi import FastAPI

from app.balances.get_balances import router as balances_router
from app.deposit.create_deposit_request import router as create_deposit_router
from app.deposit.get_deposit_request import router as get_deposit_router
from app.exchange_allocation.get_exchange_allocation import (
    router as get_exchange_allocation_router,
)
from app.exchange_allocation.create_exchange_allocation import (
    router as exchange_allocation_router,
)
from app.operations.get_operation import router as operations_router
from app.withdrawal.create_withdrawal_request import (
    router as create_withdrawal_router,
)
from app.withdrawal.get_withdrawal_request import router as get_withdrawal_router

app = FastAPI(title="Broker API Gateway", version="1.0")

app.include_router(create_deposit_router)
app.include_router(get_deposit_router)
app.include_router(create_withdrawal_router)
app.include_router(get_withdrawal_router)
app.include_router(balances_router)
app.include_router(exchange_allocation_router)
app.include_router(get_exchange_allocation_router)
app.include_router(operations_router)


@app.get("/")
def health_check():
    return {"status": "ok"}
