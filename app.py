from utils.validators import validate_webhook
from flask import Flask, request
from logger import log_info
from services.messaging_service import send_message
from database.database import (
    create_database,
    save_webhook,
    get_all_webhooks,
    search_webhooks,
    delete_webhook,
    update_webhook
)

app = Flask(__name__)

create_database()

@app.route("/")
def home():
    return "Prototype Service is running!"

@app.route("/webhook",methods=["POST"])
def webhook():
    data = request.json
    valid, message = validate_webhook(data)
    if not valid:
        return{
            "status": "error",
            "message" : message
        },400
    name = data.get("name")
    message = data.get("message")
    save_webhook(name,message)
    log_info(f"Webhook Received:{data}")

    return{
        "status":"success",
        "message":"Webhook received"
    }

@app.route("/webhooks", methods=["GET"])
def all_webhooks():
    name = request.args.get("name")

    if name:
        rows = search_webhooks(name)
    else:
        rows = get_all_webhooks()

    data =[]

    for row in rows:
        data.append({
            "id" : row[0],
            "name" : row[1],
            "message" : row[2],
            "timestamp" : row[3]
        })

    return {
        "status" : "success",
        "count"  : len(data),
        "data"   : data
    }  

@app.route("/send-message", methods=["POST"])
def send():
    try:
        data = request.json

        result = send_message(
            data["name"],
            data["message"]
        )

        log_info(f"Telegram message sent: {data}")

        return result

    except Exception as e:
        log_info(f"Error sending message: {str(e)}")

        return {
            "status": "error",
            "message": "Failed to send message"
        }, 500

@app.route("/send-message", methods=["GET"])
def send_message_info():
    return {
        "endpoint": "/send-message",
        "method": "POST",
        "description": "This endpoint sends a Telegram message.",
        "request_body": {
            "name": "string",
            "message": "string"
        }
    }

@app.route("/webhooks/<int:id>", methods=["DELETE"])
def remove_webhook(id):
    deleted = delete_webhook(id)

    if deleted == 0:
        return{
            "status" : "error",
            "message" : "Webhook not found"
        },404
    return {
        "status" : "success",
        "message" : "Webhook deleted successfully"
    }

@app.route("/webhooks/<int:id>", methods=["PUT"])
def edit_webhook(id):

    data = request.json

    valid,message = validate_webhook(data)

    if not valid:
        return{
            "status":"error",
            "message":message
        },400

    updated = update_webhook(
        id,
        data["name"],
        data["message"]
    )
    if updated == 0:
        return{
            "status":"error",
            "message":"Webhook not found"
        },400
    return{
        "status":"success",
        "message":"Webhook Updated successfully"
    } 

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)