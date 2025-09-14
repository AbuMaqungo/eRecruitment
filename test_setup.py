#!/usr/bin/env python3
"""
Simple test script to verify the setup is working
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_imports():
    """Test if all required modules can be imported"""
    try:
        from src import create_app
        from src.models import JobPost, Application
        from src.utils.database import db
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test if configuration is loaded correctly"""
    try:
        from src.config import Config
        config = Config()
        print(f"✅ Configuration loaded: {config.SQLALCHEMY_DATABASE_URI}")
        return True
    except Exception as e:
        print(f"❌ Config error: {e}")
        return False

def test_database_connection():
    """Test database connection"""
    try:
        from src import create_app
        from src.utils.database import db
        
        app = create_app()
        with app.app_context():
            db.engine.connect()
            print("✅ Database connection successful")
            return True
    except Exception as e:
        print(f"❌ Database connection error: {e}")
        return False

if __name__ == "__main__":
    print("Testing eRecruitment setup...")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config,
        test_database_connection
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
            results.append(False)
    
    print("=" * 50)
    if all(results):
        print("🎉 All tests passed! Setup is working correctly.")
        sys.exit(0)
    else:
        print("❌ Some tests failed. Please check your setup.")
        sys.exit(1)