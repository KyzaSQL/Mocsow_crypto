from fastapi import APIRouter, Header
from pydantic import BaseModel, Field
from app.error_models import ErrorResponse

router = APIRouter(tags=["operations"])


class OperationResponse(BaseModel):
    operation_id: str = Field(..., example="op_wdr_001")
    operation_type: str = Field(..., example="withdrawal_request")
    resource_id: str = Field(..., example="wdr_001")
    status: str = Field(..., example="processing")
    status_details: str = Field(..., example="AML screening in progress")
    correlation_id: str = Field(..., example="corr_op_001")
    created_at: str = Field(..., example="2026-05-17T12:00:00Z")
    updated_at: str = Field(..., example="2026-05-17T12:03:00Z")


@router.get(
    "/api/v1/operations/{operation_id}",
    response_model=OperationResponse,
    summary="Get operation status",
    responses={
        403: {
            "model": ErrorResponse,
            "description": "Forbidden operation access",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "AUTH_FORBIDDEN_PARTICIPANT",
                        "error_message": "Broker is not allowed to access this operation",
                        "details": "Operation op_001 belongs to another broker contour",
                        "correlation_id": "corr_op_403_001",
                    }
                }
            },
        },
        404: {
            "model": ErrorResponse,
            "description": "Operation not found",
            "content": {
                "application/json": {
                    "example": {
                        "error_code": "OPERATION_NOT_FOUND",
                        "error_message": "Operation not found",
                        "details": "Operation op_404 does not exist",
                        "correlation_id": "corr_op_404_001",
                    }
                }
            },
        },
    },
)
def get_operation(
    operation_id: str,
    x_request_id: str | None = Header(default=None, alias="X-Request-ID"),
    x_broker_id: str | None = Header(default=None, alias="X-Broker-ID"),
):
    return OperationResponse(
        operation_id=operation_id,
        operation_type="withdrawal_request",
        resource_id="wdr_001",
        status="processing",
        status_details="AML screening in progress",
        correlation_id=x_request_id or "corr_op_001",
        created_at="2026-05-17T12:00:00Z",
        updated_at="2026-05-17T12:03:00Z",
    )
