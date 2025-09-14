#!/usr/bin/env python3
"""
Simple test without circular imports
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_imports():
    """Test if basic modules can be imported"""
    try:
        import flask
        from flask_sqlalchemy import SQLAlchemy
        print("✅ Basic imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test if configuration can be loaded"""
    try:
        # Import config directly without circular dependencies
        import sys
        sys.path.insert(0, os.path.dirname(__file__))
        
        from src.config import Config
        config = Config()
        print(f"✅ Configuration loaded: {config.SQLALCHEMY_DATABASE_URI}")
        return True
    except Exception as e:
        print(f"❌ Config error: {e}")
        return False

def test_database_connection():
    """Test database connection directly"""
    try:
        from src.utils.database import db
        from flask import Flask
        from src.config import Config
        
        app = Flask(__name__)
        app.config.from_object(Config)
        db.init_app(app)
        
        with app.app_context():
            # Try to connect to database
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
        print()
    
    print("=" * 50)
    if all(results):
        print("🎉 All tests passed! Setup is working correctly.")
    else:
        print("❌ Some tests failed. Please check your setup.")