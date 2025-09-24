from twilio.rest import Client
from django.conf import settings

def send_whatsapp_quote(quote):
    """
    Send a WhatsApp message to admin when a new quotation request is submitted.
    """
    # ⚠️ Best practice: Store credentials in settings or environment variables
    account_sid = getattr(settings, "TWILIO_ACCOUNT_SID", "ACxxxxxx")
    auth_token = getattr(settings, "TWILIO_AUTH_TOKEN", "xxxxxxxx")
    client = Client(account_sid, auth_token)

    owner_number = "whatsapp:+254101830727"     # Your WhatsApp number (must be sandbox joined)
    twilio_number = "whatsapp:+14155238886"     # Twilio sandbox number

    message_body = f"""
🔔 New Solar Quotation Request!

Name: {quote.first_name} {quote.last_name}
Email: {quote.email}
Phone: {quote.phone}
Location: {quote.location}

💡 Monthly Bill: {quote.get_monthly_bill_display()}

🕒 Submitted: {quote.submitted_at.strftime("%Y-%m-%d %H:%M")}
    """

    client.messages.create(
        from_=twilio_number,
        body=message_body,
        to=owner_number
    )
