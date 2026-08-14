1. Home API
GET /

Purpose

Checks whether the Flask application is running.

Response

{
    "message":"Prototype Service is running!"
}
2. Receive Webhook
POST /webhook

Request

{
    "name":"Mohini",
    "message":"Hello Mentor"
}

Response

{
    "status":"success",
    "message":"Webhook received"
}
3. Get All Webhooks
GET /webhooks

Response

{
    "status":"success",
    "count":1,
    "data":[
        {
            "id":1,
            "name":"Mohini",
            "message":"Hello Mentor",
            "timestamp":"2026-07-20 15:03:08"
        }
    ]
}
4. Search Webhook
GET /webhooks?name=Mohini

Response

{
    "status":"success",
    "count":1,
    "data":[]
}
5. Update Webhook
PUT /webhooks/1

Request

{
    "name":"Mohini",
    "message":"Updated Message"
}

Response

{
    "status":"success",
    "message":"Webhook Updated successfully"
}
6. Delete Webhook
DELETE /webhooks/1

Response

{
    "status":"success",
    "message":"Webhook deleted successfully"
}
7. Send Telegram Message
POST /send-message

Request
{
    "name":"Mohini",
    "message":"Hello from Telegram"
}

Response
{
    "status":"success",
    "message":"Message sent successfully"
}