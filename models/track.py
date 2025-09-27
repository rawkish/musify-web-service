# Track model
"""
Track data model for music library service
"""

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime, timedelta

@dataclass
class Track:
    """Track model class"""
    id: str
    title: str
    artist: str
    album: str
    genre: str
    duration: timedelta  # Track length
    file_path: str
    file_size: int  # Size in bytes
    bit_rate: int  # Bit rate in kbps
    sample_rate: int  # Sample rate in Hz
    created_at: datetime
    updated_at: Optional[datetime] = None
    is_available: bool = True
    
    def to_dict(self) -> dict:
        """Convert track to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'artist': self.artist,
            'album': self.album,
            'genre': self.genre,
            'duration': str(self.duration),
            'file_path': self.file_path,
            'file_size': self.file_size,
            'bit_rate': self.bit_rate,
            'sample_rate': self.sample_rate,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'is_available': self.is_available
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Track':
        """Create track from dictionary"""
        track = cls(
            id=data['id'],
            title=data['title'],
            artist=data['artist'],
            album=data['album'],
            genre=data['genre'],
            duration=timedelta(seconds=float(data['duration'].split(':')[-1])) if ':' in data['duration'] else timedelta(seconds=float(data['duration'])),
            file_path=data['file_path'],
            file_size=data['file_size'],
            bit_rate=data['bit_rate'],
            sample_rate=data['sample_rate'],
            created_at=datetime.fromisoformat(data['created_at']),
            is_available=data.get('is_available', True)
        )
        if data.get('updated_at'):
            track.updated_at = datetime.fromisoformat(data['updated_at'])
        return track
    
    @property
    def duration_str(self) -> str:
        """Get duration as formatted string (MM:SS)"""
        total_seconds = int(self.duration.total_seconds())
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"