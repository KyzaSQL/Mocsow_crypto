from fastapi import APIRouter, Header
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["balances"])


class BalanceItem(BaseModel):
    asset_code: str = Field(..., example="USDT")
    total: float = Field(..., example=1150.0)
    available: float = Field(..., example=1000.0)
    held: float = Field(..., example=150.0)
    quarantined: float = Field(..., example=0.0)


class BalancesResponse(BaseModel):
    account_id: str = Field(..., example="acc_001")
    balances: list[BalanceItem]
    updated_at: str = Field(..., example="2026-05-17T12:05:00Z")
    correlation_id: str = Field(..., example="corr_bal_001")


@router.get(
    "/api/v1/accounts/{account_id}/balances",
    response_model=BalancesResponse,
    summary="Get account balances",
    responses={
        403: {
            "model": ErrorResponse,
            "description": "Forbidden broker action",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "AUTH_FORBIDDEN_PARTICIPANT",
                        "error_message": "Broker is not allowed to access this account",
                        "details": "Account acc_001 is not assigned to the requesting broker",
                        "correlation_id": "corr_bal_403_001",
                    }
                }
            },
        },
        404: {
            "model": ErrorResponse,
            "description": "Account not found",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "ACCOUNT_NOT_FOUND",
                        "error_message": "Account not found",
                        "details": "Broker account acc_404 does not exist",
                        "correlation_id": "corr_bal_404_001",
                    }
                }
            },
        },
    },
)
def get_balances(
    account_id: str,
    x_request_id: str | None = Header(default=None, alias="X-Request-ID"),
    x_broker_id: str | None = Header(default=None, alias="X-Broker-ID"),
):
    return BalancesResponse(
        account_id=account_id,
        balances=[
            BalanceItem(
                asset_code="USDT",
                total=1150.0,
                available=1000.0,
                held=150.0,
                quarantined=0.0,
            )
        ],
        updated_at="2026-05-17T12:05:00Z",
        correlation_id=x_request_id or "corr_bal_001",
    )
