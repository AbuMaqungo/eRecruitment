import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def seed_database():
    try:
        # Import the necessary modules
        from src import create_app
        from src.models import User, db
        
        # Create the app
        app = create_app()
        
        with app.app_context():
            # Create admin user
            admin = User.query.filter_by(username='admin').first()
            if not admin:
                admin = User(username='admin', email='admin@company.com', role='admin')
                admin.set_password('admin123')
                db.session.add(admin)
                print('✅ Admin user created: admin / admin123')
            else:
                print('⚠️  Admin user already exists')
            
            # Create HR user
            hr = User.query.filter_by(username='hr').first()
            if not hr:
                hr = User(username='hr', email='hr@company.com', role='management')
                hr.set_password('hr123')
                db.session.add(hr)
                print('✅ HR user created: hr / hr123')
            else:
                print('⚠️  HR user already exists')
            
            # Create test HR user
            hr_test = User.query.filter_by(username='hrtest').first()
            if not hr_test:
                hr_test = User(username='hrtest', email='hr.test@company.com', role='management')
                hr_test.set_password('hrtest123')
                db.session.add(hr_test)
                print('✅ Test HR user created: hrtest / hrtest123')
            else:
                print('⚠️  Test HR user already exists')
            
            db.session.commit()
            print('🎉 Database seeding completed successfully!')
            
    except Exception as e:
        print(f'❌ Error seeding database: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    print("Starting database seeding...")
    seed_database()