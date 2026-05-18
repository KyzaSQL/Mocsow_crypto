from fastapi import APIRouter, Header
from pydantic import BaseModel, Field

from app.error_models import ErrorResponse

router = APIRouter(tags=["exchange_allocation"])


class ExchangeAllocationDetailsResponse(BaseModel):
    allocation_id: str = Field(..., example="alloc_001")
    operation_id: str = Field(..., example="op_alloc_001")
    status: str = Field(..., example="processing")
    status_details: str = Field(..., example="Exchange acknowledgement pending")
    broker_account_id: str = Field(..., example="acc_001")
    asset_code: str = Field(..., example="USDT")
    amount: float = Field(..., example=500.0)
    exchange_contour_id: str = Field(..., example="exchange_moex_001")
    hold_status: str = Field(..., example="held")
    hold_amount: float = Field(..., example=500.0)
    correlation_id: str = Field(..., example="corr_alloc_get_001")


@router.get(
    "/api/v1/exchange-allocations/{allocation_id}",
    response_model=ExchangeAllocationDetailsResponse,
    summary="Get exchange allocation",
    responses={
        403: {
            "model": ErrorResponse,
            "description": "Forbidden broker action",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "AUTH_FORBIDDEN_PARTICIPANT",
                        "error_message": "Broker is not allowed to access this resource",
                        "details": "Requested allocation belongs to another broker contour",
                        "correlation_id": "corr_alloc_get_403_001",
                    }
                }
            },
        },
        404: {
            "model": ErrorResponse,
            "description": "Exchange allocation not found",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "EXCHANGE_ALLOCATION_NOT_FOUND",
                        "error_message": "Exchange allocation not found",
                        "details": "Exchange allocation alloc_404 does not exist",
                        "correlation_id": "corr_alloc_get_404_001",
                    }
                }
            },
        },
    },
)
def get_exchange_allocation(
    allocation_id: str,
    x_request_id: str | None = Header(default=None, alias="X-Request-ID"),
    x_broker_id: str | None = Header(default=None, alias="X-Broker-ID"),
):
    return ExchangeAllocationDetailsResponse(
        allocation_id=allocation_id,
        operation_id="op_alloc_001",
        status="processing",
        status_details="Exchange acknowledgement pending",
        broker_account_id="acc_001",
        asset_code="USDT",
        amount=500.0,
        exchange_contour_id="exchange_moex_001",
        hold_status="held",
        hold_amount=500.0,
        correlation_id=x_request_id or "corr_alloc_get_001",
    )
