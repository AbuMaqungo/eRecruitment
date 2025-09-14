import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

database_url = os.environ.get('DATABASE_URL')
print(f"Trying to connect with: {database_url}")

try:
    engine = create_engine(database_url)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT current_user"))
        user = result.scalar()
        print(f"✅ Connected as user: {user}")
except Exception as e:
    print(f"❌ Connection failed: {e}")