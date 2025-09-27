# Music service
"""
Core business logic for music library operations
"""

from typing import List, Optional, Dict
from datetime import datetime
import uuid

from ..models.user import User
from ..models.track import Track
from ..models.playlist import Playlist

class MusicService:
    """Core music library business logic"""
    
    def __init__(self):
        # In-memory storage for demo purposes
        # In production, this would connect to a database
        self.users: Dict[str, User] = {}
        self.tracks: Dict[str, Track] = {}
        self.playlists: Dict[str, Playlist] = {}
    
    # User operations
    def create_user(self, username: str, email: str, first_name: str, last_name: str) -> User:
        """Create a new user"""
        user_id = str(uuid.uuid4())
        user = User(
            id=user_id,
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            created_at=datetime.now()
        )
        self.users[user_id] = user
        return user
    
    def get_user(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        return self.users.get(user_id)
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        for user in self.users.values():
            if user.username == username:
                return user
        return None
    
    # Track operations
    def add_track(self, title: str, artist: str, album: str, genre: str, 
                  duration: int, file_path: str, file_size: int, 
                  bit_rate: int, sample_rate: int) -> Track:
        """Add a new track to the library"""
        track_id = str(uuid.uuid4())
        track = Track(
            id=track_id,
            title=title,
            artist=artist,
            album=album,
            genre=genre,
            duration=datetime.timedelta(seconds=duration),
            file_path=file_path,
            file_size=file_size,
            bit_rate=bit_rate,
            sample_rate=sample_rate,
            created_at=datetime.now()
        )
        self.tracks[track_id] = track
        return track
    
    def get_track(self, track_id: str) -> Optional[Track]:
        """Get track by ID"""
        return self.tracks.get(track_id)
    
    def search_tracks(self, query: str) -> List[Track]:
        """Search tracks by title, artist, or album"""
        query_lower = query.lower()
        results = []
        for track in self.tracks.values():
            if (query_lower in track.title.lower() or 
                query_lower in track.artist.lower() or 
                query_lower in track.album.lower()):
                results.append(track)
        return results
    
    def get_tracks_by_artist(self, artist: str) -> List[Track]:
        """Get all tracks by an artist"""
        return [track for track in self.tracks.values() 
                if track.artist.lower() == artist.lower()]
    
    def get_tracks_by_album(self, album: str) -> List[Track]:
        """Get all tracks from an album"""
        return [track for track in self.tracks.values() 
                if track.album.lower() == album.lower()]
    
    # Playlist operations
    def create_playlist(self, name: str, user_id: str, description: str = None, 
                       is_public: bool = False) -> Optional[Playlist]:
        """Create a new playlist"""
        if user_id not in self.users:
            return None
            
        playlist_id = str(uuid.uuid4())
        playlist = Playlist(
            id=playlist_id,
            name=name,
            description=description,
            user_id=user_id,
            is_public=is_public
        )
        self.playlists[playlist_id] = playlist
        return playlist
    
    def get_playlist(self, playlist_id: str) -> Optional[Playlist]:
        """Get playlist by ID"""
        return self.playlists.get(playlist_id)
    
    def get_user_playlists(self, user_id: str) -> List[Playlist]:
        """Get all playlists for a user"""
        return [playlist for playlist in self.playlists.values() 
                if playlist.user_id == user_id]
    
    def add_track_to_playlist(self, playlist_id: str, track_id: str, user_id: str) -> bool:
        """Add a track to a playlist"""
        playlist = self.get_playlist(playlist_id)
        track = self.get_track(track_id)
        
        if not playlist or not track:
            return False
            
        # Check if user owns the playlist
        if playlist.user_id != user_id:
            return False
            
        playlist.add_track(track_id)
        return True
    
    def remove_track_from_playlist(self, playlist_id: str, track_id: str, user_id: str) -> bool:
        """Remove a track from a playlist"""
        playlist = self.get_playlist(playlist_id)
        
        if not playlist:
            return False
            
        # Check if user owns the playlist
        if playlist.user_id != user_id:
            return False
            
        return playlist.remove_track(track_id)
    
    def get_playlist_tracks(self, playlist_id: str) -> List[Track]:
        """Get all tracks in a playlist"""
        playlist = self.get_playlist(playlist_id)
        if not playlist:
            return []
            
        tracks = []
        for track_id in playlist.track_ids:
            track = self.get_track(track_id)
            if track:
                tracks.append(track)
        return tracks