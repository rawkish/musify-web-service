# Unit tests for music service
"""
Unit tests for the music library service
"""

import unittest
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.music_service import MusicService
from services.auth_service import AuthService
from models.user import User
from models.track import Track
from models.playlist import Playlist

class TestMusicService(unittest.TestCase):
    """Test cases for MusicService"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.music_service = MusicService()
        self.auth_service = AuthService()
    
    def test_create_user(self):
        """Test user creation"""
        user = self.music_service.create_user(
            "testuser", "test@example.com", "Test", "User"
        )
        
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.first_name, "Test")
        self.assertEqual(user.last_name, "User")
        self.assertTrue(user.is_active)
        
    def test_get_user(self):
        """Test getting user by ID"""
        user = self.music_service.create_user(
            "testuser2", "test2@example.com", "Test2", "User2"
        )
        
        retrieved_user = self.music_service.get_user(user.id)
        self.assertIsNotNone(retrieved_user)
        self.assertEqual(retrieved_user.username, "testuser2")
        
    def test_add_track(self):
        """Test adding a track"""
        track = self.music_service.add_track(
            title="Test Song",
            artist="Test Artist",
            album="Test Album",
            genre="Test Genre",
            duration=180,  # 3 minutes
            file_path="/path/to/test.mp3",
            file_size=5242880,  # 5MB
            bit_rate=320,
            sample_rate=44100
        )
        
        self.assertIsNotNone(track)
        self.assertEqual(track.title, "Test Song")
        self.assertEqual(track.artist, "Test Artist")
        self.assertEqual(track.album, "Test Album")
        self.assertEqual(track.genre, "Test Genre")
        self.assertTrue(track.is_available)
        
    def test_search_tracks(self):
        """Test track search functionality"""
        # Add test tracks
        track1 = self.music_service.add_track(
            "Rock Song", "Rock Artist", "Rock Album", "Rock", 
            200, "/path/rock.mp3", 6000000, 320, 44100
        )
        track2 = self.music_service.add_track(
            "Pop Song", "Pop Artist", "Pop Album", "Pop", 
            180, "/path/pop.mp3", 5000000, 256, 44100
        )
        
        # Search by title
        results = self.music_service.search_tracks("Rock Song")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Rock Song")
        
        # Search by artist
        results = self.music_service.search_tracks("Pop Artist")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].artist, "Pop Artist")
        
    def test_create_playlist(self):
        """Test playlist creation"""
        user = self.music_service.create_user(
            "playlistuser", "playlist@example.com", "Playlist", "User"
        )
        
        playlist = self.music_service.create_playlist(
            "My Playlist", user.id, "Test playlist", is_public=True
        )
        
        self.assertIsNotNone(playlist)
        self.assertEqual(playlist.name, "My Playlist")
        self.assertEqual(playlist.user_id, user.id)
        self.assertEqual(playlist.description, "Test playlist")
        self.assertTrue(playlist.is_public)
        
    def test_add_track_to_playlist(self):
        """Test adding tracks to playlist"""
        user = self.music_service.create_user(
            "trackuser", "track@example.com", "Track", "User"
        )
        
        track = self.music_service.add_track(
            "Playlist Song", "Playlist Artist", "Playlist Album", "Pop",
            210, "/path/playlist.mp3", 6500000, 320, 44100
        )
        
        playlist = self.music_service.create_playlist(
            "Track Playlist", user.id
        )
        
        success = self.music_service.add_track_to_playlist(
            playlist.id, track.id, user.id
        )
        
        self.assertTrue(success)
        self.assertEqual(playlist.track_count, 1)
        self.assertIn(track.id, playlist.track_ids)
        
    def test_get_playlist_tracks(self):
        """Test retrieving tracks from playlist"""
        user = self.music_service.create_user(
            "getuser", "get@example.com", "Get", "User"
        )
        
        track1 = self.music_service.add_track(
            "Track 1", "Artist 1", "Album 1", "Genre 1",
            180, "/path/track1.mp3", 5000000, 256, 44100
        )
        track2 = self.music_service.add_track(
            "Track 2", "Artist 2", "Album 2", "Genre 2",
            200, "/path/track2.mp3", 5500000, 320, 44100
        )
        
        playlist = self.music_service.create_playlist(
            "Get Tracks Playlist", user.id
        )
        
        self.music_service.add_track_to_playlist(playlist.id, track1.id, user.id)
        self.music_service.add_track_to_playlist(playlist.id, track2.id, user.id)
        
        tracks = self.music_service.get_playlist_tracks(playlist.id)
        
        self.assertEqual(len(tracks), 2)
        track_titles = [track.title for track in tracks]
        self.assertIn("Track 1", track_titles)
        self.assertIn("Track 2", track_titles)

class TestAuthService(unittest.TestCase):
    """Test cases for AuthService"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.auth_service = AuthService()
    
    def test_password_hashing(self):
        """Test password hashing and verification"""
        password = "testpassword123"
        hashed = self.auth_service.hash_password(password)
        
        self.assertNotEqual(password, hashed)
        self.assertTrue(self.auth_service.verify_password(password, hashed))
        self.assertFalse(self.auth_service.verify_password("wrongpassword", hashed))
    
    def test_user_registration(self):
        """Test user registration"""
        user = self.auth_service.register_user(
            "authuser", "authpass123", "auth@example.com", "Auth", "User"
        )
        
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "authuser")
        self.assertEqual(user.email, "auth@example.com")
        
        # Test duplicate username
        duplicate = self.auth_service.register_user(
            "authuser", "otherpass", "other@example.com", "Other", "User"
        )
        self.assertIsNone(duplicate)
    
    def test_user_authentication(self):
        """Test user authentication"""
        # Register user
        user = self.auth_service.register_user(
            "loginuser", "loginpass123", "login@example.com", "Login", "User"
        )
        
        # Test successful login
        token = self.auth_service.authenticate_user("loginuser", "loginpass123")
        self.assertIsNotNone(token)
        
        # Test failed login
        failed_token = self.auth_service.authenticate_user("loginuser", "wrongpass")
        self.assertIsNone(failed_token)
    
    def test_session_validation(self):
        """Test session token validation"""
        # Register and authenticate user
        user = self.auth_service.register_user(
            "sessionuser", "sessionpass123", "session@example.com", "Session", "User"
        )
        token = self.auth_service.authenticate_user("sessionuser", "sessionpass123")
        
        # Validate session
        session = self.auth_service.validate_session(token)
        self.assertIsNotNone(session)
        self.assertEqual(session['username'], "sessionuser")
        
        # Test invalid token
        invalid_session = self.auth_service.validate_session("invalidtoken")
        self.assertIsNone(invalid_session)
    
    def test_logout(self):
        """Test user logout"""
        # Register and authenticate user
        user = self.auth_service.register_user(
            "logoutuser", "logoutpass123", "logout@example.com", "Logout", "User"
        )
        token = self.auth_service.authenticate_user("logoutuser", "logoutpass123")
        
        # Logout
        success = self.auth_service.logout_user(token)
        self.assertTrue(success)
        
        # Verify session is invalid
        session = self.auth_service.validate_session(token)
        self.assertIsNone(session)

if __name__ == '__main__':
    unittest.main()