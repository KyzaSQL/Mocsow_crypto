from fastapi import APIRouter, Body, Header, status
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["deposit"])


class DepositRequestBody(BaseModel):
    client_ref: str = Field(..., example="client_001")
    asset_code: str = Field(..., example="USDT")
    network_code: str = Field(..., example="TRON")
    external_request_id: str = Field(..., example="broker_dep_req_001")


class DepositRequestResponse(BaseModel):
    operation_id: str = Field(..., example="op_dep_001")
    resource_id: str = Field(..., example="dep_req_001")
    status: str = Field(..., example="created")
    status_details: str = Field(..., example="Deposit request accepted for processing")
    deposit_address: str = Field(..., example="TXYZ123456789")
    qr_payload: str = Field(..., example="tron:TXYZ123456789?asset=USDT")
    qr_code: str = Field(..., example="https://api.example.com/qr/dep_req_001.png")
    expires_at: str = Field(..., example="2026-05-17T15:00:00Z")
    ttl_seconds: int = Field(..., example=1800)
    min_confirmations: int = Field(..., example=12)
    correlation_id: str = Field(..., example="corr_dep_001")


@router.post(
    "/api/v1/deposit-requests",
    response_model=DepositRequestResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Create deposit request",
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
                        "correlation_id": "corr_dep_401_001",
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
                                "error_message": "Broker is not allowed to perform this operation",
                                "details": "Broker participant is not active in the custody contour",
                                "correlation_id": "corr_dep_403_001",
                            },
                        },
                        "forbidden_asset_or_network": {
                            "summary": "Forbidden asset or network",
                            "value": {
                                "error_code": "AUTH_FORBIDDEN_ASSET_OR_NETWORK",
                                "error_message": "Broker is not allowed to use this asset or network",
                                "details": "Broker participant is not enabled for asset USDT on network TRON",
                                "correlation_id": "corr_dep_403_002",
                            },
                        },
                    }
                }
            },
        },
        409: {
            "model": ErrorResponse,
            "description": "Duplicate request conflict",
            "content": {
                "application/json": {
                    "examples": {
                        "duplicate_request": {
                            "summary": "Duplicate request",
                            "value": {
                                "error_code": "DUPLICATE_REQUEST",
                                "error_message": "Duplicate business request detected",
                                "details": "external_request_id broker_dep_req_001 has already been processed",
                                "correlation_id": "corr_dep_409_001",
                            },
                        },
                        "outside_time_window": {
                            "summary": "Request outside allowed time window",
                            "value": {
                                "error_code": "REQUEST_OUTSIDE_ALLOWED_TIME_WINDOW",
                                "error_message": "Request timestamp is outside the allowed time window",
                                "details": "X-Timestamp differs from gateway time by more than the allowed replay-protection window",
                                "correlation_id": "corr_dep_409_002",
                            },
                        },
                    }
                }
            },
        },
        422: {
            "model": ErrorResponse,
            "description": "Invalid asset or network",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "VALIDATION_INVALID_ASSET_OR_NETWORK",
                        "error_message": "Unsupported asset or network",
                        "details": "Asset USDT is not enabled for network ETH in the current integration contour",
                        "correlation_id": "corr_dep_422_001",
                    }
                }
            },
        },
        503: {
            "model": ErrorResponse,
            "description": "Deposit address allocation unavailable",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "DEPOSIT_ADDRESS_ALLOCATION_UNAVAILABLE",
                        "error_message": "Unable to allocate deposit address",
                        "details": "Blockchain adapter for TRON is temporarily unavailable",
                        "correlation_id": "corr_dep_503_001",
                    }
                }
            },
        },
    },
)
def create_deposit_request(
    payload: DepositRequestBody = Body(...),
    x_request_id: str = Header(..., alias="X-Request-ID"),
    x_broker_id: str = Header(..., alias="X-Broker-ID"),
    x_signature: str = Header(..., alias="X-Signature"),
    x_timestamp: str = Header(..., alias="X-Timestamp"),
    x_idempotency_key: str = Header(..., alias="X-Idempotency-Key"),
):
    return DepositRequestResponse(
        operation_id="op_dep_001",
        resource_id="dep_req_001",
        status="created",
        status_details="Deposit request accepted for processing",
        deposit_address="TXYZ123456789",
        qr_payload="tron:TXYZ123456789?asset=USDT",
        qr_code="https://api.example.com/qr/dep_req_001.png",
        expires_at="2026-05-17T15:00:00Z",
        ttl_seconds=1800,
        min_confirmations=12,
        correlation_id=x_request_id,
    )
