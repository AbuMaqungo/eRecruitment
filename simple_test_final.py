#!/usr/bin/env python3
"""
Final simple test without circular imports
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_imports():
    """Test if basic modules can be imported"""
    try:
        from src import create_app
        from src.utils.database import db
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test if configuration can be loaded"""
    try:
        from src.config import Config
        config = Config()
        print(f"✅ Configuration loaded: {config.SQLALCHEMY_DATABASE_URI}")
        return True
    except Exception as e:
        print(f"❌ Config error: {e}")
        return False

def test_app_creation():
    """Test if Flask app can be created"""
    try:
        from src import create_app
        app = create_app()
        print("✅ Flask app created successfully")
        return True
    except Exception as e:
        print(f"❌ App creation error: {e}")
        return False

if __name__ == "__main__":
    print("Final eRecruitment setup test...")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config,
        test_app_creation
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            results.append(False)
        print()
    
    print("=" * 50)
    if all(results):
        print("🎉 All tests passed! Setup is working correctly.")
        print("\nYou can now run: py app.py")
    else:
        print("❌ Some tests failed. Please check your setup.")