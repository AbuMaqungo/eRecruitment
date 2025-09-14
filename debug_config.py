import os
from dotenv import load_dotenv
from src.config import Config

load_dotenv()

print("Environment variables:")
print(f"DATABASE_URL: {os.environ.get('DATABASE_URL')}")
print(f"SECRET_KEY: {os.environ.get('SECRET_KEY')}")

print("\nConfig values:")
config = Config()
print(f"SQLALCHEMY_DATABASE_URI: {config.SQLALCHEMY_DATABASE_URI}")
print(f"SECRET_KEY: {config.SECRET_KEY}")