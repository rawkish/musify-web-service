# music_library_service/app.py

from flask import Flask
from flask_cors import CORS
from spyne import Application, rpc, ServiceBase, Unicode, Integer, Float, Iterable, ComplexModel
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import click
from lxml import etree

# Import models and services
from models.user import Base, User
from services import auth_service, music_service

# --- Database Setup ---
engine = create_engine('sqlite:///music_library.db')
Session = sessionmaker(bind=engine)
db_session = Session()

# --- Spyne Complex Types (Data Structures for API Responses) ---

class TrackInfo(ComplexModel):
    id = Integer
    title = Unicode
    artist = Unicode
    average_rating = Float

class PlaylistInfo(ComplexModel):
    id = Integer
    name = Unicode

class TrackInPlaylist(ComplexModel):
    id = Integer
    title = Unicode
    artist = Unicode


# --- Spyne Service Definition ---
class MusicLibraryService(ServiceBase):
    @rpc(Unicode, Unicode, Unicode, _returns=Unicode)
    def registerUser(ctx, username, email, password):
        try:
            user = auth_service.register_user_logic(db_session, username, email, password)
            return f"User '{user.username}' created successfully with ID {user.id}."
        except ValueError as e:
            return f"Error: {str(e)}"

    @rpc(Unicode, Unicode, _returns=Unicode)
    def authenticateUser(ctx, username, password):
        token = auth_service.authenticate_user_logic(db_session, username, password)
        if token:
            return token
        return "Authentication failed. Invalid credentials."

    @rpc(Unicode, Unicode, Unicode, Unicode, Float, Unicode, _returns=Unicode)
    def addTrackToLibrary(ctx, title, artist, album, genre, duration, file_path):
        try:
            track = music_service.add_track_logic(db_session, title, artist, album, genre, duration, file_path)
            return f"Track '{track.title}' added with ID {track.id}."
        except ValueError as e:
            return f"Error: {str(e)}"

    @rpc(Unicode, Integer, Integer, _returns=Iterable(Unicode))
    def searchTrackByTitle(ctx, title, limit=10, offset=0):
        tracks = music_service.search_tracks_logic(db_session, title, 'title', limit, offset)
        return [f"ID: {t.id}, Title: {t.title}, Artist: {t.artist}, Path:{t.file_path}" for t in tracks]

    @rpc(Integer, Unicode, _returns=Unicode)
    def createPlaylist(ctx, user_id, playlist_name):
        try:
            playlist = music_service.create_playlist_logic(db_session, user_id, playlist_name)
            return f"Playlist '{playlist.name}' created with ID {playlist.id} for user {user_id}."
        except Exception as e:
            return f"Error: {str(e)}"

    @rpc(Integer, Integer, Integer, _returns=Unicode)
    def rateTrack(ctx, user_id, track_id, rating):
        try:
            music_service.rate_track_logic(db_session, user_id, track_id, rating)
            return f"Track {track_id} rated {rating} by user {user_id}."
        except ValueError as e:
            return f"Error: {str(e)}"
        
    @rpc(_returns=Iterable(TrackInfo))
    def getAllTracks(ctx):
        """Returns a list of all tracks with their average rating."""
        tracks_with_ratings = music_service.get_all_tracks_logic(db_session)
        for track in tracks_with_ratings:
            yield TrackInfo(
                id=track.id, 
                title=track.title, 
                artist=track.artist, 
                average_rating=track.average_rating
            )

    @rpc(Integer, _returns=Iterable(PlaylistInfo))
    def getUserPlaylists(ctx, user_id):
        """Returns all playlists for a specific user."""
        playlists = music_service.get_user_playlists_logic(db_session, user_id)
        for p in playlists:
            yield PlaylistInfo(id=p.id, name=p.name)

    @rpc(Integer, _returns=Iterable(TrackInPlaylist))
    def getPlaylistTracks(ctx, playlist_id):
        """Returns all tracks within a specific playlist."""
        tracks = music_service.get_playlist_tracks_logic(db_session, playlist_id)
        for track in tracks:
            yield TrackInPlaylist(id=track.id, title=track.title, artist=track.artist)




# --- Flask App and Spyne Integration ---
app = Flask(__name__)
CORS(app)

# Create the Spyne application
spyne_app = Application([MusicLibraryService],
    tns='music.library.service',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

# Create a WSGI wrapper and mount it on the Flask app
# This is the modern way to integrate Spyne with Flask
app.wsgi_app = WsgiApplication(spyne_app)


# --- Command-Line Interface for DB management ---
@app.cli.command("initdb")
def initdb_command():
    """Initializes the database."""
    Base.metadata.create_all(engine)
    click.echo("Initialized the database.")


if __name__ == '__main__':
    # Note: Flask's default development server is not ideal for this setup.
    # For production, you would use a proper WSGI server like Gunicorn or uWSGI.
    # For development, we'll run it this way, but the server running the SOAP
    # service is the WsgiApplication, not the Flask dev server itself.
    from wsgiref.simple_server import make_server
    
    server = make_server('127.0.0.1', 5000, app)
    print("Listening on port 5000...")
    print("WSDL is available at http://127.0.0.1:5000/?wsdl")
    server.serve_forever()