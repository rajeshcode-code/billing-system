import pytest
from pydantic import ValidationError

from app.schemas.billing import BillingRequest


def test_valid_billing_request():
    request = BillingRequest(
        customer_email="rajesh@example.com",
        items=[
            {
                "product_id": "LAP001",
                "quantity": 1,
            }
        ],
        paid_amount=61500,
    )

    assert request.customer_email == "rajesh@example.com"
    assert request.items[0].product_id == "LAP001"
    assert request.items[0].quantity == 1
    assert request.paid_amount == 61500


def test_invalid_quantity():
    with pytest.raises(ValidationError):
        BillingRequest(
            customer_email="rajesh@example.com",
            items=[
                {
                    "product_id": "LAP001",
                    "quantity": 0,
                }
            ],
            paid_amount=61500,
        )


def test_invalid_email():
    with pytest.raises(ValidationError):
        BillingRequest(
            customer_email="invalid-email",
            items=[
                {
                    "product_id": "LAP001",
                    "quantity": 1,
                }
            ],
            paid_amount=61500,
        )


def test_empty_items():
    with pytest.raises(ValidationError):
        BillingRequest(
            customer_email="rajesh@example.com",
            items=[],
            paid_amount=61500,
        )


def test_invalid_paid_amount():
    with pytest.raises(ValidationError):
        BillingRequest(
            customer_email="rajesh@example.com",
            items=[
                {
                    "product_id": "LAP001",
                    "quantity": 1,
                }
            ],
            paid_amount=0,
        )