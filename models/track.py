# music_library_service/models/track.py

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .user import Base
import datetime

class Track(Base):
    __tablename__ = 'tracks'

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    artist = Column(String(200), nullable=False)
    album = Column(String(200))
    genre = Column(String(50))
    duration = Column(Float) # in seconds
    file_path = Column(String(500), nullable=False, unique=True)
    release_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    ratings = relationship("UserRating", back_populates="track")