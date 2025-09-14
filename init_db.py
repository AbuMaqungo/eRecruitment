from src import create_app
from src.utils.database import db
from src.models import User, JobPost, Application

def initialize_database():
    app = create_app()
    
    with app.app_context():
        try:
            # Create all tables
            db.create_all()
            print("✅ Database tables created successfully!")
            
            # Show what tables were created
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()
            print(f"Created tables: {tables}")
            
        except Exception as e:
            print(f"❌ Error creating tables: {e}")

if __name__ == '__main__':
    initialize_database()