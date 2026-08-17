import smtplib
from email.message import EmailMessage

from app.config import settings
from app.schemas.billing import BillingResponse


def send_invoice_email(
    customer_email: str,
    billing: BillingResponse,
) -> None:
    message = EmailMessage()

    message["Subject"] = f"Invoice #{billing.purchase_id}"
    message["From"] = settings.smtp_from_email
    message["To"] = customer_email

    body = f"""
Dear Customer,

Thank you for your purchase.

Invoice ID: {billing.purchase_id}
Customer Email: {customer_email}

Total Without Tax: ₹{billing.total_without_tax}
Total Tax: ₹{billing.total_tax}
Total Payable: ₹{billing.total_payable}
Paid Amount: ₹{billing.paid_amount}
Balance: ₹{billing.balance_amount}

Items:
"""

    for item in billing.items:
        body += f"""
Product: {item.product_name}
Quantity: {item.quantity}
Unit Price: ₹{item.unit_price}
Purchase Price: ₹{item.purchase_price}
Tax: {item.tax_percentage}%
Tax Amount: ₹{item.tax_amount}
Total: ₹{item.total_price}
"""

    body += """

Regards,
Billing System
"""

    message.set_content(body)

    with smtplib.SMTP(
        settings.smtp_host,
        settings.smtp_port,
    ) as smtp:
        smtp.starttls()

        smtp.login(
            settings.smtp_username,
            settings.smtp_password,
        )

        smtp.send_message(message)