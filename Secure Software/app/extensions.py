# Initialises the database extension
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

db = SQLAlchemy()

# Handles authentication
login_manager = LoginManager()

# Hashes and verifies passwords
bcrypt = Bcrypt()

# Protects forms and POST requests
csrf = CSRFProtect()

# Adds login rate limiting
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[]
)