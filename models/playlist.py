# Playlist model
"""
Playlist data model for music library service
"""

from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class Playlist:
    """Playlist model class"""
    id: str
    name: str
    description: Optional[str]
    user_id: str  # Owner of the playlist
    track_ids: List[str] = field(default_factory=list)
    is_public: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        """Convert playlist to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'user_id': self.user_id,
            'track_ids': self.track_ids.copy(),
            'is_public': self.is_public,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Playlist':
        """Create playlist from dictionary"""
        playlist = cls(
            id=data['id'],
            name=data['name'],
            description=data.get('description'),
            user_id=data['user_id'],
            track_ids=data.get('track_ids', []).copy(),
            is_public=data.get('is_public', False),
            created_at=datetime.fromisoformat(data['created_at'])
        )
        if data.get('updated_at'):
            playlist.updated_at = datetime.fromisoformat(data['updated_at'])
        return playlist
    
    def add_track(self, track_id: str) -> None:
        """Add a track to the playlist"""
        if track_id not in self.track_ids:
            self.track_ids.append(track_id)
            self.updated_at = datetime.now()
    
    def remove_track(self, track_id: str) -> bool:
        """Remove a track from the playlist"""
        if track_id in self.track_ids:
            self.track_ids.remove(track_id)
            self.updated_at = datetime.now()
            return True
        return False
    
    @property
    def track_count(self) -> int:
        """Get number of tracks in playlist"""
        return len(self.track_ids)