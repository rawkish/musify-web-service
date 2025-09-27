# music_library_service/tests/test_service.py

import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models.user import Base
from services.auth_service import register_user_logic

class AuthServiceTestCase(unittest.TestCase):
    def setUp(self):
        # Use an in-memory SQLite database for testing
        self.engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def tearDown(self):
        self.session.close()
        Base.metadata.drop_all(self.engine)

    def test_register_user(self):
        """Test user registration."""
        user = register_user_logic(self.session, 'testuser', 'test@example.com', 'password123')
        self.assertIsNotNone(user.id)
        self.assertEqual(user.username, 'testuser')

    def test_register_duplicate_user(self):
        """Test registering a user with a username that already exists."""
        register_user_logic(self.session, 'testuser', 'test@example.com', 'password123')
        with self.assertRaises(ValueError):
            register_user_logic(self.session, 'testuser', 'another@example.com', 'password456')

if __name__ == '__main__':
    unittest.main()