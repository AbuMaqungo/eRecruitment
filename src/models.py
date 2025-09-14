from src.utils.database import db
from datetime import datetime, timedelta
from sqlalchemy import event
import uuid
from werkzeug.security import generate_password_hash, check_password_hash

class JobPost(db.Model):
    __tablename__ = 'job_posts'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    department = db.Column(db.String(100), nullable=False)
    closing_date = db.Column(db.DateTime, nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship with applications
    applications = db.relationship('Application', backref='job_post', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<JobPost {self.title}>'

class Application(db.Model):
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    ref_number = db.Column(db.String(20), unique=True, nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20))
    id_number = db.Column(db.String(13))

    # File paths for uploaded documents
    cv_path = db.Column(db.String(300))
    qualifications_path = db.Column(db.String(300))
    id_document_path = db.Column(db.String(300))

    # Application status
    status = db.Column(db.String(20), default='Submitted')  # Submitted, Reviewed, Rejected, Shortlisted, Hired

    # Timestamps
    date_submitted = db.Column(db.DateTime, default=datetime.utcnow)
    date_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Foreign key to job post
    job_post_id = db.Column(db.Integer, db.ForeignKey('job_posts.id'), nullable=False)

    def __repr__(self):
        return f'<Application {self.ref_number}>'

    def generate_ref_number(self):
        """Generate a unique reference number"""
        timestamp = datetime.utcnow().strftime('%Y%m%d')
        unique_id = uuid.uuid4().hex[:6].upper()
        return f'APP-{timestamp}-{unique_id}'

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='management')  # management, admin
    is_active = db.Column(db.Boolean, default=True)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.role == 'admin'
    
    def __repr__(self):
        return f'<User {self.username}>'

# Automatic reference number generation
@event.listens_for(Application, 'before_insert')
def generate_application_ref(mapper, connection, target):
    if not target.ref_number:
        target.ref_number = target.generate_ref_number()

# Remove the cleanup_old_applications function for now to avoid circular imports