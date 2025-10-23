from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import stripe
import os

router = APIRouter()

# Set your Stripe secret key
stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_...")

class PaymentRequest(BaseModel):
    amount: int   # in cents
    method: str   # e.g. "card"

class VerifyRequest(BaseModel):
    payment_intent_id: str

@router.post("/create")
async def create_payment(request: PaymentRequest):
    try:
        intent = stripe.PaymentIntent.create(
            amount=request.amount,
            currency="usd",
            payment_method_types=[request.method],
            description="Test payment via Stripe + FastAPI"
        )
        return {
            "clientSecret": intent.client_secret,
            "paymentIntentId": intent.id
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/verify")
async def verify_payment(req: VerifyRequest):
    try:
        intent = stripe.PaymentIntent.retrieve(req.payment_intent_id)
        if intent.status == "succeeded":
            return {"paid": True}
        else:
            return {"paid": False, "status": intent.status}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
