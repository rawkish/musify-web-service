# music_library_service/services/auth_service.py

import jwt
import datetime
from models.user import User

# A simple secret key. In a real application, load this from a config file.
SECRET_KEY = "your-very-secret-key"

def register_user_logic(session, username, email, password):
    """Handles user registration logic."""
    if session.query(User).filter_by(username=username).first():
        raise ValueError("Username already exists.")
    if session.query(User).filter_by(email=email).first():
        raise ValueError("Email already exists.")

    new_user = User(username=username, email=email)
    new_user.set_password(password)
    session.add(new_user)
    session.commit()
    return new_user

def authenticate_user_logic(session, username, password):
    """Handles user authentication and token generation."""
    user = session.query(User).filter_by(username=username).first()
    if user and user.check_password(password):
        # Generate JWT token
        payload = {
            'user_id': user.id,
            'username': user.username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
        return token
    return None