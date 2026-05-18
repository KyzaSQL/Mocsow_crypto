from fastapi import APIRouter, Body, Header, status
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["withdrawal"])


class WithdrawalRequestBody(BaseModel):
    client_ref: str = Field(..., example="client_001")
    asset_code: str = Field(..., example="USDT")
    network_code: str = Field(..., example="TRON")
    amount: float = Field(..., example=100.5, gt=0)
    destination_address: str = Field(..., example="TXYZ123456789")
    external_request_id: str = Field(..., example="broker_wdr_req_001")


class WithdrawalRequestResponse(BaseModel):
    operation_id: str = Field(..., example="op_wdr_001")
    resource_id: str = Field(..., example="wdr_001")
    status: str = Field(..., example="created")
    status_details: str = Field(
        ..., example="Withdrawal request accepted for processing"
    )
    hold_status: str = Field(..., example="held")
    hold_amount: float = Field(..., example=100.5)
    correlation_id: str = Field(..., example="corr_wdr_001")


@router.post(
    "/api/v1/withdrawal-requests",
    response_model=WithdrawalRequestResponse,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Create withdrawal request",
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
                        "correlation_id": "corr_wdr_401_001",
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
                                "error_message": "Broker is not allowed to perform this withdrawal",
                                "details": "Broker participant is suspended for outbound asset movement",
                                "correlation_id": "corr_wdr_403_001",
                            },
                        },
                        "forbidden_asset_or_network": {
                            "summary": "Forbidden asset or network",
                            "value": {
                                "error_code": "AUTH_FORBIDDEN_ASSET_OR_NETWORK",
                                "error_message": "Broker is not allowed to use this asset or network",
                                "details": "Broker participant is not enabled for outbound USDT transfers on network TRON",
                                "correlation_id": "corr_wdr_403_002",
                            },
                        },
                    }
                }
            },
        },
        409: {
            "model": ErrorResponse,
            "description": "Insufficient balance or duplicate request",
            "content": {
                "application/json": {
                    "examples": {
                        "insufficient_balance": {
                            "summary": "Insufficient available balance",
                            "value": {
                                "error_code": "BALANCE_INSUFFICIENT_AVAILABLE_FUNDS",
                                "error_message": "Insufficient available balance",
                                "details": "Requested amount 1000.0 exceeds available balance 850.0",
                                "correlation_id": "corr_wdr_409_001",
                            },
                        },
                        "duplicate_request": {
                            "summary": "Duplicate request",
                            "value": {
                                "error_code": "DUPLICATE_REQUEST",
                                "error_message": "Duplicate business request detected",
                                "details": "external_request_id broker_wdr_req_001 has already been processed",
                                "correlation_id": "corr_wdr_409_002",
                            },
                        },
                        "outside_time_window": {
                            "summary": "Request outside allowed time window",
                            "value": {
                                "error_code": "REQUEST_OUTSIDE_ALLOWED_TIME_WINDOW",
                                "error_message": "Request timestamp is outside the allowed time window",
                                "details": "X-Timestamp differs from gateway time by more than the allowed replay-protection window",
                                "correlation_id": "corr_wdr_409_003",
                            },
                        },
                    }
                }
            },
        },
        422: {
            "model": ErrorResponse,
            "description": "Invalid destination address or request data",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "VALIDATION_INVALID_DESTINATION_ADDRESS",
                        "error_message": "Destination address is invalid",
                        "details": "Destination address format is invalid for network TRON",
                        "correlation_id": "corr_wdr_422_001",
                    }
                }
            },
        },
        503: {
            "model": ErrorResponse,
            "description": "AML provider or blockchain adapter unavailable",
            "content": {
                "application/json": {
                    "examples": {
                        "aml_unavailable": {
                            "summary": "AML provider unavailable",
                            "value": {
                                "error_code": "AML_PROVIDER_UNAVAILABLE",
                                "error_message": "AML provider is unavailable",
                                "details": "Unable to complete risk screening for destination address at this time",
                                "correlation_id": "corr_wdr_503_001",
                            },
                        },
                        "blockchain_unavailable": {
                            "summary": "Blockchain adapter unavailable",
                            "value": {
                                "error_code": "BLOCKCHAIN_ADAPTER_UNAVAILABLE",
                                "error_message": "Blockchain adapter is unavailable",
                                "details": "TRON outbound transport adapter is temporarily unavailable",
                                "correlation_id": "corr_wdr_503_002",
                            },
                        },
                    }
                }
            },
        },
    },
)
def create_withdrawal_request(
    payload: WithdrawalRequestBody = Body(...),
    x_request_id: str = Header(..., alias="X-Request-ID"),
    x_broker_id: str = Header(..., alias="X-Broker-ID"),
    x_signature: str = Header(..., alias="X-Signature"),
    x_timestamp: str = Header(..., alias="X-Timestamp"),
    x_idempotency_key: str = Header(..., alias="X-Idempotency-Key"),
):
    return WithdrawalRequestResponse(
        operation_id="op_wdr_001",
        resource_id="wdr_001",
        status="created",
        status_details="Withdrawal request accepted for processing",
        hold_status="held",
        hold_amount=payload.amount,
        correlation_id=x_request_id,
    )
