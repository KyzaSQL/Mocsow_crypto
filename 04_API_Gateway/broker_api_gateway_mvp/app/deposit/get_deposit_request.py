from fastapi import APIRouter, Header
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["deposit"])


class DepositRequestDetailsResponse(BaseModel):
    deposit_request_id: str = Field(..., example="dep_req_001")
    operation_id: str = Field(..., example="op_dep_001")
    client_ref: str = Field(..., example="client_001")
    status: str = Field(..., example="address_allocated")
    asset_code: str = Field(..., example="USDT")
    network_code: str = Field(..., example="TRON")
    deposit_address: str = Field(..., example="TXYZ123456789")
    qr_payload: str = Field(..., example="tron:TXYZ123456789?asset=USDT")
    qr_code: str = Field(..., example="https://api.example.com/qr/dep_req_001.png")
    expires_at: str = Field(..., example="2026-05-17T15:00:00Z")
    ttl_seconds: int = Field(..., example=1800)
    min_confirmations: int = Field(..., example=12)
    correlation_id: str = Field(..., example="corr_dep_get_001")


@router.get(
    "/api/v1/deposit-requests/{deposit_request_id}",
    response_model=DepositRequestDetailsResponse,
    summary="Get deposit request",
    responses={
        403: {
            "model": ErrorResponse,
            "description": "Forbidden broker action",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "AUTH_FORBIDDEN_PARTICIPANT",
                        "error_message": "Broker is not allowed to access this resource",
                        "details": "Requested deposit request belongs to another broker contour",
                        "correlation_id": "corr_dep_get_403_001",
                    }
                }
            },
        },
        404: {
            "model": ErrorResponse,
            "description": "Deposit request not found",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "DEPOSIT_REQUEST_NOT_FOUND",
                        "error_message": "Deposit request not found",
                        "details": "Deposit request dep_req_404 does not exist",
                        "correlation_id": "corr_dep_get_404_001",
                    }
                }
            },
        },
    },
)
def get_deposit_request(
    deposit_request_id: str,
    x_request_id: str | None = Header(default=None, alias="X-Request-ID"),
    x_broker_id: str | None = Header(default=None, alias="X-Broker-ID"),
):
    return DepositRequestDetailsResponse(
        deposit_request_id=deposit_request_id,
        operation_id="op_dep_001",
        client_ref="client_001",
        status="address_allocated",
        asset_code="USDT",
        network_code="TRON",
        deposit_address="TXYZ123456789",
        qr_payload="tron:TXYZ123456789?asset=USDT",
        qr_code="https://api.example.com/qr/dep_req_001.png",
        expires_at="2026-05-17T15:00:00Z",
        ttl_seconds=1800,
        min_confirmations=12,
        correlation_id=x_request_id or "corr_dep_get_001",
    )
