from fastapi import APIRouter, Header
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["withdrawal"])


class WithdrawalRequestDetailsResponse(BaseModel):
    withdrawal_request_id: str = Field(..., example="wdr_001")
    operation_id: str = Field(..., example="op_wdr_001")
    client_ref: str = Field(..., example="client_001")
    status: str = Field(..., example="processing")
    status_details: str = Field(..., example="AML screening in progress")
    asset_code: str = Field(..., example="USDT")
    network_code: str = Field(..., example="TRON")
    amount: float = Field(..., example=100.5)
    destination_address: str = Field(..., example="TXYZ123456789")
    hold_status: str = Field(..., example="held")
    hold_amount: float = Field(..., example=100.5)
    transaction_hash: str | None = Field(default=None, example="0xabc123")
    correlation_id: str = Field(..., example="corr_wdr_get_001")


@router.get(
    "/api/v1/withdrawal-requests/{withdrawal_request_id}",
    response_model=WithdrawalRequestDetailsResponse,
    summary="Get withdrawal request",
    responses={
        403: {
            "model": ErrorResponse,
            "description": "Forbidden broker action",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "AUTH_FORBIDDEN_PARTICIPANT",
                        "error_message": "Broker is not allowed to access this resource",
                        "details": "Requested withdrawal request belongs to another broker contour",
                        "correlation_id": "corr_wdr_get_403_001",
                    }
                }
            },
        },
        404: {
            "model": ErrorResponse,
            "description": "Withdrawal request not found",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "WITHDRAWAL_REQUEST_NOT_FOUND",
                        "error_message": "Withdrawal request not found",
                        "details": "Withdrawal request wdr_404 does not exist",
                        "correlation_id": "corr_wdr_get_404_001",
                    }
                }
            },
        },
    },
)
def get_withdrawal_request(
    withdrawal_request_id: str,
    x_request_id: str | None = Header(default=None, alias="X-Request-ID"),
    x_broker_id: str | None = Header(default=None, alias="X-Broker-ID"),
):
    return WithdrawalRequestDetailsResponse(
        withdrawal_request_id=withdrawal_request_id,
        operation_id="op_wdr_001",
        client_ref="client_001",
        status="processing",
        status_details="AML screening in progress",
        asset_code="USDT",
        network_code="TRON",
        amount=100.5,
        destination_address="TXYZ123456789",
        hold_status="held",
        hold_amount=100.5,
        transaction_hash=None,
        correlation_id=x_request_id or "corr_wdr_get_001",
    )
