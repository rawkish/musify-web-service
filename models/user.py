# User model
"""
User data model for music library service
"""

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime

@dataclass
class User:
    """User model class"""
    id: str
    username: str
    email: str
    first_name: str
    last_name: str
    created_at: datetime
    last_login: Optional[datetime] = None
    is_active: bool = True
    
    def to_dict(self) -> dict:
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'created_at': self.created_at.isoformat(),
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'is_active': self.is_active
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        """Create user from dictionary"""
        user = cls(
            id=data['id'],
            username=data['username'],
            email=data['email'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            created_at=datetime.fromisoformat(data['created_at']),
            is_active=data.get('is_active', True)
        )
        if data.get('last_login'):
            user.last_login = datetime.fromisoformat(data['last_login'])
        return user