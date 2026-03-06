
import sqlite3
import os

db_path = 'd:\\healthcare\\backend\\healthcare.db'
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
        print(f"Table {table_name}: {count} rows")
        if table_name == 'users':
            cursor.execute("SELECT email, role, full_name FROM users;")
            users = cursor.fetchall()
            for user in users:
                print(f"User: {user}")
    conn.close()
else:
    print(f"Database {db_path} not found")
