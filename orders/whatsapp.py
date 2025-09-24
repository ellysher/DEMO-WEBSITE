from twilio.rest import Client

def send_whatsapp_message(order):
    # Twilio credentials (better stored in settings or env variables!)
    account_sid = "AC7f15d61dd9a85f1dc94f4fabe3d9bcd5"
    auth_token = "0dca4d55107340aee55faf6c2cf4bc03"
    client = Client(account_sid, auth_token)

    owner_number = "whatsapp:+254101830727"     # Must have joined Twilio sandbox
    twilio_number = "whatsapp:+14155238886"     # Official Twilio WhatsApp sandbox number

    order_items = "\n".join(
        [f"{item.quantity} x {item.product.name} @ {item.price}" for item in order.items.all()]
    )
    message_body = f"""
📦 New Order Received!
Order ID: {order.id}
Customer: {order.full_name} 
Email: {order.email}
Phone: {order.phone_number}
Location: {order.location}

Items:
{order_items}

Total: {order.get_total_cost()} KES
    """

    client.messages.create(
        from_=twilio_number,
        body=message_body,
        to=owner_number
    )
