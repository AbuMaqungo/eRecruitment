import os
import sys
from dotenv import load_dotenv

# Add the parent directory to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

load_dotenv()

def seed_database():
    # Import after setting up the path
    from src import create_app
    from src.models import User, db
    
    app = create_app()
    
    with app.app_context():
        # Create admin user
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', email='admin@company.com', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            print('Admin user created: admin / admin123')
        
        # Create HR user
        hr = User.query.filter_by(username='hr').first()
        if not hr:
            hr = User(username='hr', email='hr@company.com', role='management')
            hr.set_password('hr123')
            db.session.add(hr)
            print('HR user created: hr / hr123')
        
        db.session.commit()
        print('Database seeding completed!')

if __name__ == '__main__':
    seed_database()