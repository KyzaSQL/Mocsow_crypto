from fastapi import APIRouter, Body, Header, status
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["exchange_allocation"])


class ExchangeAllocationRequestBody(BaseModel):
    broker_account_id: str = Field(..., example="acc_001")
    asset_code: str = Field(..., example="USDT")
    amount: float = Field(..., example=500.0, gt=0)
    exchange_contour_id: str = Field(..., example="exchange_moex_001")
    external_request_id: str = Field(..., example="broker_alloc_req_001")


class ExchangeAllocationResponse(BaseModel):
    operation_id: str = Field(..., example="op_alloc_001")
    resource_id: str = Field(..., example="alloc_001")
    status: str = Field(..., example="created")
    status_details: str = Field(
        ..., example="Exchange allocation request accepted for processing"
    )
    hold_status: str = Field(..., example="held")
    hold_amount: float = Field(..., example=500.0)
    correlation_id: str = Field(..., example="corr_alloc_001")


@router.post(
    "/api/v1/exchange-allocations",
    response_model=ExchangeAllocationResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Create exchange allocation",
    responses={
        401: {
            "model": ErrorResponse,
            "description": "Broker authentication failed",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "UNAUTHORIZED_BROKER_REQUEST",
                        "error_message": "Broker request authentication failed",
                        "details": "Request signature is invalid or broker credentials are not recognized",
                        "correlation_id": "corr_alloc_401_001",
                    }
                }
            },
        },
        403: {
            "model": ErrorResponse,
            "description": "Forbidden broker action",
            "content": {
                "application/json": {
                    "examples": {
                        "forbidden_participant": {
                            "summary": "Forbidden participant",
                            "value": {
                                "error_code": "AUTH_FORBIDDEN_PARTICIPANT",
                                "error_message": "Broker is not allowed to allocate trading limits",
                                "details": "Broker participant is not active in the exchange allocation contour",
                                "correlation_id": "corr_alloc_403_001",
                            },
                        },
                        "forbidden_asset_or_network": {
                            "summary": "Forbidden asset or network",
                            "value": {
                                "error_code": "AUTH_FORBIDDEN_ASSET_OR_NETWORK",
                                "error_message": "Broker is not allowed to use this asset or network",
                                "details": "Broker participant is not enabled to allocate USDT collateral into the selected exchange contour",
                                "correlation_id": "corr_alloc_403_002",
                            },
                        },
                    }
                }
            },
        },
        409: {
            "model": ErrorResponse,
            "description": "Insufficient collateral or duplicate request",
            "content": {
                "application/json": {
                    "examples": {
                        "insufficient_collateral": {
                            "summary": "Insufficient collateral",
                            "value": {
                                "error_code": "BALANCE_INSUFFICIENT_COLLATERAL",
                                "error_message": "Insufficient collateral for exchange allocation",
                                "details": "Requested limit 500.0 exceeds available collateral 300.0",
                                "correlation_id": "corr_alloc_409_001",
                            },
                        },
                        "duplicate_request": {
                            "summary": "Duplicate request",
                            "value": {
                                "error_code": "DUPLICATE_REQUEST",
                                "error_message": "Duplicate business request detected",
                                "details": "external_request_id broker_alloc_req_001 has already been processed",
                                "correlation_id": "corr_alloc_409_002",
                            },
                        },
                        "outside_time_window": {
                            "summary": "Request outside allowed time window",
                            "value": {
                                "error_code": "REQUEST_OUTSIDE_ALLOWED_TIME_WINDOW",
                                "error_message": "Request timestamp is outside the allowed time window",
                                "details": "X-Timestamp differs from gateway time by more than the allowed replay-protection window",
                                "correlation_id": "corr_alloc_409_003",
                            },
                        },
                    }
                }
            },
        },
        503: {
            "model": ErrorResponse,
            "description": "Exchange integration unavailable",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "EXCHANGE_INTEGRATION_UNAVAILABLE",
                        "error_message": "Exchange integration is unavailable",
                        "details": "Unable to deliver confirmed trading limit to exchange contour",
                        "correlation_id": "corr_alloc_503_001",
                    }
                }
            },
        },
    },
)
def create_exchange_allocation(
    payload: ExchangeAllocationRequestBody = Body(...),
    x_request_id: str = Header(..., alias="X-Request-ID"),
    x_broker_id: str = Header(..., alias="X-Broker-ID"),
    x_signature: str = Header(..., alias="X-Signature"),
    x_timestamp: str = Header(..., alias="X-Timestamp"),
    x_idempotency_key: str = Header(..., alias="X-Idempotency-Key"),
):
    return ExchangeAllocationResponse(
        operation_id="op_alloc_001",
        resource_id="alloc_001",
        status="created",
        status_details="Exchange allocation request accepted for processing",
        hold_status="held",
        hold_amount=payload.amount,
        correlation_id=x_request_id,
    )
