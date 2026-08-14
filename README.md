# Prototype Service

## Project Overview

Prototype Service is a Flask-based backend application that demonstrates messaging API integration, webhook handling, and CRUD operations using SQLite. The project integrates with the Telegram Bot API to send real-time messages.

---

## Features

- Send messages using Telegram Bot API
- Receive webhook events
- Store webhook data in SQLite
- Search webhook records
- Update webhook records
- Delete webhook records
- Configuration using .env
- Basic logging
- Modular project structure

---

## Technologies Used

- Python
- Flask
- SQLite
- Telegram Bot API
- Postman

---

## Folder Structure

prototype-service/
│
├── app.py
├── config.py
├── logger.py
├── requirements.txt
├── .env
│
├── database/
│ └── database.py
│
├── services/
│ └── messaging_service.py
│
├── utils/
│ └── validators.py

---

## Installation

1. Clone the repository

2. Create virtual environment

```
python -m venv venv
```

3. Activate virtual environment

Windows

```
venv\Scripts\activate
```

4. Install dependencies

```
pip install -r requirements.txt
```

5. Create .env file

```
TELEGRAM_BOT_TOKEN=YOUR_TOKEN
TELEGRAM_API_URL=https://api.telegram.org
TELEGRAM_CHAT_ID=YOUR_CHAT_ID
```

6. Run application

```
python app.py
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Home |
| POST | /webhook | Receive webhook |
| GET | /webhooks | Get all webhooks |
| GET | /webhooks?name= | Search webhook |
| PUT | /webhooks/<id> | Update webhook |
| DELETE | /webhooks/<id> | Delete webhook |
| POST | /send-message | Send Telegram message |