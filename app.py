import os
from dotenv import load_dotenv
from src import create_app

# Load environment variables
load_dotenv()

# Use production config if environment is production
if os.environ.get('FLASK_ENV') == 'production':
    from production_config import Config
    app = create_app(Config)
else:
    app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=app.config.get('DEBUG', False))