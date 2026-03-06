import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()
db_url = os.environ.get('DATABASE_URL')
print(f"DEBUG: Checking DATABASE_URL: {db_url}")

if not db_url or "YOUR-PASSWORD" in db_url:
    print("ERROR: DATABASE_URL is not configured with a real password!")
    exit(1)

if db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

try:
    engine = create_engine(db_url)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT current_database();"))
        print(f"SUCCESS: Connected to {result.fetchone()[0]}")
except Exception as e:
    print(f"FAIL: Connection failed: {str(e)}")
