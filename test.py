import os
from twilio.rest import Client

# Load credentials from environment variables
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

# Safety check (helps catch setup issues early)
if not account_sid or not auth_token:
    raise Exception("Missing Twilio environment variables")

# Create client
client = Client(account_sid, auth_token)

# Send message
message = client.messages.create(
    body="Message from daily gospil",
    from_=os.getenv("TWILIO_PHONE"),   # your Twilio number
    to="+15805171674",       # your verified phone number
    media_url=['https://dailyverses.net/images/en/niv/1-peter-3-13.jpg']
)


print(f"message sent: {message.sid}")
