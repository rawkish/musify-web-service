# music_library_service/services/music_service.py

from models.track import Track
from models.playlist import Playlist, PlaylistTrack, UserRating
from sqlalchemy.orm.exc import NoResultFound

def add_track_logic(session, title, artist, album, genre, duration, file_path):
    """Adds a new track to the library."""
    if session.query(Track).filter_by(file_path=file_path).first():
        raise ValueError("Track with this file path already exists.")

    new_track = Track(
        title=title, artist=artist, album=album,
        genre=genre, duration=duration, file_path=file_path
    )
    session.add(new_track)
    session.commit()
    return new_track

def search_tracks_logic(session, query, search_by='title', limit=10, offset=0):
    """Searches for tracks by title, artist, album, or genre."""
    if search_by not in ['title', 'artist', 'album', 'genre']:
        raise ValueError("Invalid search criterion.")

    search_filter = getattr(Track, search_by).ilike(f'%{query}%')
    tracks = session.query(Track).filter(search_filter).limit(limit).offset(offset).all()
    return tracks

def get_track_details_logic(session, track_id):
    """Gets details for a specific track."""
    try:
        return session.query(Track).filter_by(id=track_id).one()
    except NoResultFound:
        raise ValueError(f"Track with ID {track_id} not found.")

def create_playlist_logic(session, user_id, name):
    """Creates a new playlist for a user."""
    playlist = Playlist(name=name, user_id=user_id)
    session.add(playlist)
    session.commit()
    return playlist

def add_track_to_playlist_logic(session, playlist_id, track_id):
    """Adds a track to a playlist."""
    playlist = session.query(Playlist).filter_by(id=playlist_id).first()
    if not playlist:
        raise ValueError("Playlist not found.")

    track = session.query(Track).filter_by(id=track_id).first()
    if not track:
        raise ValueError("Track not found.")

    # Check if track is already in the playlist
    existing_entry = session.query(PlaylistTrack).filter_by(
        playlist_id=playlist_id, track_id=track_id
    ).first()
    if existing_entry:
        raise ValueError("Track is already in the playlist.")

    # Add track to the end of the playlist
    max_position = session.query(func.max(PlaylistTrack.position)).filter_by(playlist_id=playlist_id).scalar() or 0
    
    new_playlist_track = PlaylistTrack(
        playlist_id=playlist_id,
        track_id=track_id,
        position=max_position + 1
    )
    session.add(new_playlist_track)
    session.commit()
    return playlist

def rate_track_logic(session, user_id, track_id, rating):
    """Allows a user to rate a track."""
    if not (1 <= rating <= 5):
        raise ValueError("Rating must be between 1 and 5.")

    # Check if the user has already rated this track
    existing_rating = session.query(UserRating).filter_by(user_id=user_id, track_id=track_id).first()
    if existing_rating:
        existing_rating.rating = rating
    else:
        new_rating = UserRating(user_id=user_id, track_id=track_id, rating=rating)
        session.add(new_rating)
    
    session.commit()
    return True

def get_all_tracks_logic(session):
    """Retrieves all tracks and their average ratings."""
    # Query to join Track with UserRating and calculate the average rating for each track.
    # A left join is used to include tracks that have not been rated yet.
    results = session.query(
        Track.id,
        Track.title,
        Track.artist,
        func.avg(UserRating.rating).label('average_rating')
    ).outerjoin(UserRating, Track.id == UserRating.track_id)\
     .group_by(Track.id).all()
    return results

def get_user_playlists_logic(session, user_id):
    """Retrieves all playlists for a given user."""
    return session.query(Playlist).filter_by(user_id=user_id).all()

def get_playlist_tracks_logic(session, playlist_id):
    """Retrieves all tracks within a specific playlist, in order."""
    results = session.query(Track)\
        .join(PlaylistTrack, Track.id == PlaylistTrack.track_id)\
        .filter(PlaylistTrack.playlist_id == playlist_id)\
        .order_by(PlaylistTrack.position)\
        .all()
    return results