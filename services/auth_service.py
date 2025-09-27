# Authentication service
"""
Authentication and authorization logic for music library service
"""

from typing import Optional, Dict
from datetime import datetime, timedelta
import hashlib
import secrets

from ..models.user import User

class AuthService:
    """Authentication service for user management"""
    
    def __init__(self):
        # In-memory storage for demo purposes
        self.users: Dict[str, User] = {}
        self.user_credentials: Dict[str, str] = {}  # username -> hashed_password
        self.active_sessions: Dict[str, Dict] = {}  # token -> session_info
        self.session_duration = timedelta(hours=24)
    
    def hash_password(self, password: str) -> str:
        """Hash a password using SHA-256 with salt"""
        salt = secrets.token_hex(16)
        password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
        return f"{salt}:{password_hash}"
    
    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Verify a password against its hash"""
        try:
            salt, password_hash = hashed_password.split(':')
            return hashlib.sha256((password + salt).encode()).hexdigest() == password_hash
        except ValueError:
            return False
    
    def register_user(self, username: str, password: str, email: str, 
                     first_name: str, last_name: str) -> Optional[User]:
        """Register a new user"""
        # Check if username already exists
        if username in self.user_credentials:
            return None
            
        # Check if email already exists
        for user in self.users.values():
            if user.email == email:
                return None
        
        # Create user
        from ..services.music_service import MusicService
        music_service = MusicService()
        user = music_service.create_user(username, email, first_name, last_name)
        
        # Store credentials
        self.users[user.id] = user
        self.user_credentials[username] = self.hash_password(password)
        
        return user
    
    def authenticate_user(self, username: str, password: str) -> Optional[str]:
        """Authenticate user and return session token"""
        if username not in self.user_credentials:
            return None
            
        stored_hash = self.user_credentials[username]
        if not self.verify_password(password, stored_hash):
            return None
        
        # Find user
        user = None
        for u in self.users.values():
            if u.username == username:
                user = u
                break
        
        if not user or not user.is_active:
            return None
        
        # Create session token
        token = secrets.token_urlsafe(32)
        session_info = {
            'user_id': user.id,
            'username': username,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + self.session_duration
        }
        self.active_sessions[token] = session_info
        
        # Update last login
        user.last_login = datetime.now()
        
        return token
    
    def validate_session(self, token: str) -> Optional[Dict]:
        """Validate a session token"""
        if token not in self.active_sessions:
            return None
            
        session = self.active_sessions[token]
        
        # Check if session expired
        if datetime.now() > session['expires_at']:
            del self.active_sessions[token]
            return None
        
        return session
    
    def logout_user(self, token: str) -> bool:
        """Logout user by invalidating session token"""
        if token in self.active_sessions:
            del self.active_sessions[token]
            return True
        return False
    
    def get_user_from_token(self, token: str) -> Optional[User]:
        """Get user object from session token"""
        session = self.validate_session(token)
        if not session:
            return None
            
        return self.users.get(session['user_id'])
    
    def change_password(self, username: str, old_password: str, new_password: str) -> bool:
        """Change user password"""
        if username not in self.user_credentials:
            return False
            
        stored_hash = self.user_credentials[username]
        if not self.verify_password(old_password, stored_hash):
            return False
        
        # Update password
        self.user_credentials[username] = self.hash_password(new_password)
        return True
    
    def cleanup_expired_sessions(self) -> None:
        """Remove expired sessions"""
        current_time = datetime.now()
        expired_tokens = [
            token for token, session in self.active_sessions.items()
            if current_time > session['expires_at']
        ]
        
        for token in expired_tokens:
            del self.active_sessions[token]