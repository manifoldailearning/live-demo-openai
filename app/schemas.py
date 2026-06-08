from pydantic import BaseModel, Field
from typing import Literal


class SupportAnalyzeRequest(BaseModel):
    """ API Contract for Support Analyze Request """
    customer_message: str = Field(..., description="The message from the customer",
    min_length=5, max_length=4000)

class SupportAnalyzeResult(BaseModel):
    """ API Contract for Support Analyze Result """
    intent: str = Field(..., description="The intent of the customer's message")
    urgency: Literal["low", "medium", "high"] = Field(..., description="The urgency of the customer's message")
    suggested_response: str = Field(..., description="The suggested response for the customer's message")
    needs_human_review: bool = Field(..., description="Whether the customer's message needs human review")
    reason: str = Field(..., description="The reason for the suggested response")


class SupportAnalyzeResponse(SupportAnalyzeResult):
    request_id: str 