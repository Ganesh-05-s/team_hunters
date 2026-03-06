
import sqlite3
import bcrypt

db_path = 'd:\\healthcare\\backend\\instance\\healthcare.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

new_hash = bcrypt.hashpw("password".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
cursor.execute("UPDATE users SET password_hash = ? WHERE email = 'rameshsharma@gmail.com';", (new_hash,))
conn.commit()
conn.close()
print("Ramesh's password reset to 'password'")
