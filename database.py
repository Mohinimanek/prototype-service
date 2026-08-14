from datetime import datetime
import sqlite3
import os

DATABASE_PATH = "data/webhook.db"

def create_database():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS webhooks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        message TEXT,
        timestamp TEXT
    )
    """)

    connection.commit()
    connection.close()

def save_webhook(name,message):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()
    timestamp = datetime.now().strftime("%Y/%m/%d %H:%M:%S")


    cursor.execute("""
    INSERT INTO webhooks(name, message, timestamp)
    VALUES (?, ?, ?)
    """, (name, message, timestamp))

    connection.commit()
    connection.close()

def get_all_webhooks():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
    SELECT id, name, message, timestamp
    FROM webhooks
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return rows

def search_webhooks(name):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
    SELECT id, name, message, timestamp
    FROM webhooks
    WHERE name = ?
    ORDER BY id DESC                             
    """,(name,))

    rows = cursor.fetchall()

    connection.close()

    return rows

def delete_webhook(id):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM webhooks WHERE id = ?", (id,))

    connection.commit()

    deleted = cursor.rowcount

    connection.close()

    return deleted

def update_webhook(id, name, message):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
    UPDATE webhooks
    SET name = ?, message = ?
    WHERE id = ?
    """, (name, message, id))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated
