
import sqlite3
import os

db_path = 'd:\\healthcare\\backend\\instance\\healthcare.db'
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Tables: {tables}")
    for table in tables:
        table_name = table[0]
        cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = cursor.fetchone()[0]
        print(f"\n--- Table {table_name} ({count} rows) ---")
        if table_name == 'users':
            cursor.execute("SELECT id, email, role, full_name, password_hash FROM users;")
            users = cursor.fetchall()
            for user in users:
                print(f"ID: {user[0]} | Email: {user[1]} | Role: {user[2]} | Name: {user[3]} | PW_Hash: {user[4][:20]}...")
        elif table_name == 'appointments':
            cursor.execute("SELECT id, patient_id, doctor_id, status, scheduled_time FROM appointments;")
            appts = cursor.fetchall()
            for appt in appts:
                print(f"ID: {appt[0]} | PID: {appt[1]} | DID: {appt[2]} | Status: {appt[3]} | Time: {appt[4]}")
    conn.close()
else:
    print(f"Database {db_path} not found")
