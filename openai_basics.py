from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

model = os.getenv("OPENAI_MODEL")
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model=model,
    input = ("""
    A customer says: My order is not delivered yet. I want a refund.
    Reply to the customer: We are sorry to hear that. We will refund your order in single sentence.
    """)
)

print(response.output_text)
print("--------------------------------")

print(response)