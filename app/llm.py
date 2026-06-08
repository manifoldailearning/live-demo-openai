import logging
from openai import OpenAI
from app.config import settings
from app.schemas import SupportAnalyzeResult

logger = logging.getLogger(__name__)

def analyze_support_message(customer_message: str, request_id: str) -> SupportAnalyzeResult:
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY is not set")
    client = OpenAI(api_key=settings.openai_api_key)

    logging.info("Calling OpenAI for support message analysis", extra={"request_id": request_id})

    try:
        response = client.responses.parse(
            model=settings.openai_model,
            instructions= ("""
            Yuu are a support agent. You are given a customer message 
            and you need to analyze it and return the intent, 
            urgency, suggested response, needs human review, and reason.
            """),
            input= f"Customer message: {customer_message}",
            text_format = SupportAnalyzeResult
        )
    except Exception as e:
        logging.error("Error calling OpenAI for support message analysis", extra={"request_id": request_id})
        raise e
    
    return response.output_parsed
