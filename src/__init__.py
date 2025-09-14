from flask import Flask
from src.config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    from src.utils.database import db, init_db
    init_db(app)
    
    # Initialize login manager
    from flask_login import LoginManager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'management.login'
    
    # Setup user loader
    @login_manager.user_loader
    def load_user(user_id):
        # Import here to avoid circular imports
        from src.models import User
        return User.query.get(int(user_id))
    
    # Register blueprints
    from src.routes import applicant_bp, management_bp
    app.register_blueprint(applicant_bp)
    app.register_blueprint(management_bp, url_prefix='/management')
    
    return app