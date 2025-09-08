import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "assignments.db")

# Ensure data folder exists
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

def create_connection():
    return sqlite3.connect(DB_PATH)

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            due_date TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    """)
    conn.commit()
    conn.close()

def insert_assignment(title, subject, due_date):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO assignments (title, subject, due_date) VALUES (?, ?, ?)",
        (title, subject, due_date)
    )
    conn.commit()
    conn.close()

def fetch_all_assignments():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM assignments")
    rows = cursor.fetchall()
    conn.close()
    return rows

def fetch_assignment_by_id(assignment_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM assignments WHERE id=?", (assignment_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def update_assignment(assignment_id, title, subject, due_date):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE assignments SET title=?, subject=?, due_date=? WHERE id=?",
        (title, subject, due_date, assignment_id)
    )
    conn.commit()
    conn.close()

def update_status(assignment_id, status):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE assignments SET status=? WHERE id=?", (status, assignment_id))
    conn.commit()
    conn.close()

def delete_assignment(assignment_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM assignments WHERE id=?", (assignment_id,))
    conn.commit()
    conn.close()
