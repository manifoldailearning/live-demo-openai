# openai-sdk-interview-ready-ai-app

A beginner-friendly, production-style Python demo app for a YouTube tutorial.

This project is not only about calling the OpenAI SDK. It shows how to build a small backend AI app that a learner can explain in an interview: clear input/output contracts, separated API and LLM layers, structured model output, environment-based configuration, logging, and request tracing.

## What This App Does

The app exposes one endpoint:

```text
POST /support/analyze
```

It accepts a customer support message:

```json
{
  "customer_message": "My order is delayed and I want a refund"
}
```

It returns structured analysis:

```json
{
  "intent": "refund_request",
  "urgency": "high",
  "suggested_response": "I am sorry your order is delayed. I can help check the order status and review refund options for you.",
  "needs_human_review": true,
  "reason": "The customer is asking for a refund, so a human should review the case before making a final decision.",
  "request_id": "7f0f1b3e-2c3d-4c99-ae75-39c8fd5f7f6a"
}
```

The exact wording may vary, but the response always follows the same schema.

## Why This Is Interview-Ready

Many AI tutorials stop at "send a prompt and print the response." This project adds the small engineering decisions that matter in real applications:

- The API has a clear request and response contract.
- The LLM call lives in its own service module.
- The model returns structured output validated by Pydantic.
- Every request gets a `request_id` for logs and debugging.
- Errors are handled as API responses instead of raw tracebacks.

## Folder Structure

```text
openai-sdk-interview-ready-ai-app/
  app/
    __init__.py
    main.py       # FastAPI route and HTTP error handling
    llm.py        # OpenAI SDK call and model instructions
    schemas.py    # Pydantic request and response models
    config.py     # Environment variable configuration
  openai_basics.py
  .env.example
  .gitignore
  requirements.txt
  README.md
```

## Setup

Create and enter the project folder:

```bash
cd openai-sdk-interview-ready-ai-app
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your local environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```text
OPENAI_API_KEY=your_real_api_key_here
OPENAI_MODEL=gpt-4.1-nano
```

`OPENAI_MODEL` is configurable so you can switch models without changing code.

## Start With the Single-File SDK Demo

Before looking at the FastAPI app, run this file:

```bash
python openai_sdk_basics.py
```

This file shows the smallest useful OpenAI SDK pattern:

- load `OPENAI_API_KEY` from `.env`
- create an `OpenAI` client
- send input to a model
- print the model response

After that, the FastAPI app is easier to understand because it uses the same SDK idea, but wraps it in schemas, error handling, logging, and an API endpoint.

## Run the App

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

FastAPI also gives you interactive docs:

```text
http://127.0.0.1:8000/docs
```

## Test With curl

```bash
curl -X POST "http://127.0.0.1:8000/support/analyze" \
  -H "Content-Type: application/json" \
  -d '{"customer_message":"My order is delayed and I want a refund"}'
```

## Common Errors

If you see a `500` response that says the analyzer is not configured correctly, check that `.env` exists and contains `OPENAI_API_KEY`.

If you see a `502` response, the backend started correctly but the OpenAI API call failed. Common causes are an invalid API key, network issue, billing issue, or temporary service error.

Every error response includes a `request_id`, which lets you match the API response to the server logs.

## How to Explain This Project in an Interview

"I built a small FastAPI backend that analyzes customer support messages using the official OpenAI Python SDK. The API accepts a customer message and returns structured fields like intent, urgency, suggested response, whether human review is needed, and the reason.

The important part is the architecture: FastAPI handles the HTTP boundary, Pydantic defines the input/output contract, and the OpenAI call is isolated in a separate LLM service module. I used structured output so the app receives validated fields instead of trying to parse free-form text. I also added request IDs and logging so failures can be traced."

## What This Demo Covers

- Calling OpenAI from a Python backend
- Building a simple FastAPI API
- Validating input and output with Pydantic
- Using structured output for reliable AI responses
- Separating API logic from LLM logic
- Reading configuration from environment variables
- Adding logging with `request_id`
- Handling OpenAI and configuration errors cleanly

## What This Demo Intentionally Does Not Cover

- Database storage
- Vector search or RAG
- Authentication
- Deployment
- Queues or background jobs
- A full agent framework
- Complex prompt management
- Evals or monitoring dashboards

Those are valuable production topics, but leaving them out keeps this tutorial focused on the core pattern: a clean AI backend with structured output.
