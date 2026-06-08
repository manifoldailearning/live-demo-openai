import logging
from uuid import uuid4 # request id
from fastapi import FastAPI, HTTPException
from app.llm import analyze_support_message
from app.schemas import SupportAnalyzeRequest, SupportAnalyzeResponse

app = FastAPI()

logger = logging.getLogger(__name__)

@app.post("/support/analyze", response_model=SupportAnalyzeResponse)
def analyze_support(request: SupportAnalyzeRequest) -> SupportAnalyzeResponse:

    request_id = str(uuid4())
    logger.info("Received support message analysis request", extra={"request_id": request_id})
    try:
        result = analyze_support_message(request.customer_message, request_id)
    except Exception as e:
        logger.error("Error analyzing support message", extra={"request_id": request_id}, exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
    
    return SupportAnalyzeResponse(
        request_id=request_id,
        **result.model_dump()
    )