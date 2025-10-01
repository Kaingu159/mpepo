import os
import httpx
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential

load_dotenv()

TAX_MOCK_URL = os.getenv("TAX_MOCK_URL")

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def submit_invoice(invoice_payload: dict):
    """
    Submit invoice payload to Tax Authority Mock API.
    Retries on failure up to 3 times with exponential backoff.
    """
    if not TAX_MOCK_URL:
        raise RuntimeError("TAX_MOCK_URL not configured in environment!")

    with httpx.Client(timeout=10.0) as client:
        response = client.post(TAX_MOCK_URL, json=invoice_payload)

    response.raise_for_status()
    return response.json()
