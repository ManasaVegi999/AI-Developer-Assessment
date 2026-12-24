
import sqlite3


def initialize_database():
    connection = sqlite3.connect("maintenance.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint TEXT NOT NULL,
            issue TEXT NOT NULL,
            priority TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_complaint(complaint, issue, priority):
    connection = sqlite3.connect("maintenance.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO complaints (complaint, issue, priority)
        VALUES (?, ?, ?)
    """, (complaint, issue, priority))

    connection.commit()
    connection.close()

    print("Complaint saved successfully!")
