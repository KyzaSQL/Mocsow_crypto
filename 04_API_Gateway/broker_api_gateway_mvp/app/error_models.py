from pydantic import BaseModel, Field


class ErrorResponse(BaseModel):
    error_code: str = Field(..., example="BALANCE_INSUFFICIENT_AVAILABLE_FUNDS")
    error_message: str = Field(..., example="Insufficient available balance")
    details: str | None = Field(
        default=None,
        example="Requested amount exceeds available balance",
    )
    correlation_id: str | None = Field(
        default=None,
        example="corr_7f3c9a21",
    )
