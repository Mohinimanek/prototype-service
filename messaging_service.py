import requests
from config import (
    TELEGRAM_BOT_TOKEN, 
    TELEGRAM_API_URL,
    TELEGRAM_CHAT_ID
)

def send_message(name, message):

    url = f"{TELEGRAM_API_URL}/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": f"Message from {name}\n\n{message}"
    }

    response = requests.post(url, json=payload)

    if response.status_code == 200:
        return{
        "status" : "success",
        "message" : "Message sent successfully",
        "telegram_response" : response.json()
    }

    return{
        "status":"error",
        "message":"Failed to send message",
        "telegram_response":response.text
    }