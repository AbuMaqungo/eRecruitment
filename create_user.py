from werkzeug.security import generate_password_hash
from src import create_app
from src.utils.database import db
from src.models import User

def create_abumaqungo_user():
    app = create_app()
    
    with app.app_context():
        try:
            # Check if user already exists
            existing_user = User.query.filter_by(username='AbuMaqungo').first()
            if existing_user:
                print("❌ User 'AbuMaqungo' already exists!")
                return
            
            # Create the new user
            user = User(
                username='AbuMaqungo',
                email='abumaqungo@maqungo.com',
                role='admin'
            )
            user.set_password('DcxzDrewDcxzD@91')
            
            # Add to database
            db.session.add(user)
            db.session.commit()
            
            print("✅ User 'AbuMaqungo' created successfully!")
            print(f"Username: {user.username}")
            print(f"Email: {user.email}")
            print(f"Role: {user.role}")
            print(f"Created: {user.date_created}")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error creating user: {e}")

if __name__ == '__main__':
    create_abumaqungo_user()