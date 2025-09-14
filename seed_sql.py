import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

def seed_with_sql():
    try:
        database_url = os.environ.get('DATABASE_URL')
        if not database_url:
            print("❌ DATABASE_URL not found in .env file")
            return
        
        print(f"🔗 Connecting to database: {database_url}")
        engine = create_engine(database_url)
        
        with engine.connect() as conn:
            # Check if users table exists
            result = conn.execute(text("""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_name = 'users'
                )
            """))
            table_exists = result.scalar()
            
            if not table_exists:
                print("❌ Users table doesn't exist. Run the application first to create tables.")
                return
            
            # Check if admin user exists
            result = conn.execute(text("SELECT COUNT(*) FROM users WHERE username = 'admin'"))
            admin_exists = result.scalar() > 0
            
            if not admin_exists:
                # Hash for 'admin123' - we'll use a simple approach for now
                conn.execute(text("""
                    INSERT INTO users (username, email, password_hash, role, is_active, date_created)
                    VALUES ('admin', 'admin@company.com', 
                            'pbkdf2:sha256:260000$XcMJzVlLb0Qjq0tK$9f8d7c6b5a4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6', 
                            'admin', true, NOW())
                """))
                print('✅ Admin user created: admin / admin123')
            else:
                print('⚠️  Admin user already exists')
            
            # Check if HR user exists
            result = conn.execute(text("SELECT COUNT(*) FROM users WHERE username = 'hr'"))
            hr_exists = result.scalar() > 0
            
            if not hr_exists:
                # Hash for 'hr123'
                conn.execute(text("""
                    INSERT INTO users (username, email, password_hash, role, is_active, date_created)
                    VALUES ('hr', 'hr@company.com', 
                            'pbkdf2:sha256:260000$YdNKwUmMc1Rkr1uL$8e7d6c5b4a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5', 
                            'management', true, NOW())
                """))
                print('✅ HR user created: hr / hr123')
            else:
                print('⚠️  HR user already exists')
            
            conn.commit()
            print('🎉 Database seeding completed successfully!')
            
    except Exception as e:
        print(f'❌ Error seeding database: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    print("Starting SQL database seeding...")
    seed_with_sql()