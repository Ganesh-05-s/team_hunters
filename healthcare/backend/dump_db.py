
import sqlite3
import os

db_path = 'd:\\healthcare\\backend\\instance\\healthcare.db'
output_path = 'd:\\healthcare\\backend\\db_dump.txt'

if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    with open(output_path, 'w') as f:
        for table in tables:
            table_name = table[0]
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            f.write(f"\n--- Table {table_name} ({count} rows) ---\n")
            
            cursor.execute(f"PRAGMA table_info({table_name});")
            cols = [c[1] for c in cursor.fetchall()]
            f.write(f"Columns: {', '.join(cols)}\n")
            
            cursor.execute(f"SELECT * FROM {table_name}")
            rows = cursor.fetchall()
            for row in rows:
                f.write(f"{row}\n")
    conn.close()
    print(f"Dumped to {output_path}")
else:
    print(f"Database {db_path} not found")
