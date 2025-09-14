#!/usr/bin/env python3
"""
Simple database connection test
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

def test_database_connection():
    """Test if we can connect to the database"""
    try:
        # Get database URL from environment
        database_url = os.environ.get('DATABASE_URL')
        
        if not database_url:
            print("❌ DATABASE_URL not found in environment variables")
            print("Please check your .env file")
            return False
        
        print(f"🔗 Trying to connect to: {database_url}")
        
        # Create engine and test connection
        engine = create_engine(database_url)
        
        with engine.connect() as connection:
            # Simple test query
            result = connection.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"✅ PostgreSQL Version: {version}")
            
            # Check if database exists and is accessible
            result = connection.execute(text("SELECT current_database()"))
            db_name = result.scalar()
            print(f"✅ Connected to database: {db_name}")
            
            return True
            
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing database connection...")
    print("=" * 50)
    
    if test_database_connection():
        print("🎉 Database connection successful!")
    else:
        print("❌ Database connection failed!")
        print("\nTroubleshooting tips:")
        print("1. Make sure PostgreSQL is running")
        print("2. Check your .env file has correct DATABASE_URL")
        print("3. Verify the database 'erecruitment' exists")
        print("4. Check your PostgreSQL username/password")