# music_library_service/frontend_gui.py

import sys
from suds.client import Client
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTabWidget, QFormLayout, 
    QLineEdit, QPushButton, QLabel, QTextEdit, QGroupBox, QMessageBox
)
from PyQt6.QtCore import QThread, QObject, pyqtSignal

# --- Configuration ---
WSDL_URL = 'http://127.0.0.1:5000/?wsdl'

# --- Worker for Threading ---
# This class runs network operations in a separate thread to keep the GUI responsive.
class Worker(QObject):
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, client, method_name, *args, **kwargs):
        super().__init__()
        self.client = client
        self.method_name = method_name
        self.args = args
        self.kwargs = kwargs

    def run(self):
        try:
            method_to_call = getattr(self.client.service, self.method_name)
            result = method_to_call(*self.args, **self.kwargs)
            
            # Format list results for display
            if isinstance(result, list) and len(result) > 0 and isinstance(result[0], list):
                 result_text = "\n".join(str(item) for item in result[0])
            else:
                 result_text = str(result)

            self.finished.emit(result_text)
        except Exception as e:
            self.error.emit(f"An error occurred: {e}")


# --- Main Application Window ---
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.thread = None
        self.worker = None
        
        # Initialize SOAP client
        try:
            self.client = Client(WSDL_URL, timeout=5)
        except Exception as e:
            QMessageBox.critical(self, "Connection Error", 
                f"Could not connect to the SOAP service at {WSDL_URL}.\n"
                f"Please ensure the backend server (app.py) is running.\n\nDetails: {e}")
            sys.exit(1)

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Music Library Client')
        self.setGeometry(100, 100, 600, 500)

        # Main layout
        main_layout = QVBoxLayout(self)

        # Tabs for different functionalities
        tabs = QTabWidget()
        tabs.addTab(self.create_user_tab(), "User Management")
        tabs.addTab(self.create_music_tab(), "Music Library")
        tabs.addTab(self.create_playlist_tab(), "Playlists & Ratings")
        
        main_layout.addWidget(tabs)

        # Results area
        self.results_area = QTextEdit()
        self.results_area.setReadOnly(True)
        self.results_area.setPlaceholderText("Server responses will appear here...")
        main_layout.addWidget(QLabel("Server Response:"))
        main_layout.addWidget(self.results_area)

    def create_user_tab(self):
        """Creates the User Management tab with Register and Authenticate forms."""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Registration Group
        reg_group = QGroupBox("Register New User")
        reg_layout = QFormLayout()
        self.reg_username = QLineEdit()
        self.reg_email = QLineEdit()
        self.reg_password = QLineEdit()
        self.reg_password.setEchoMode(QLineEdit.EchoMode.Password)
        reg_button = QPushButton("Register")
        reg_button.clicked.connect(self.register_user)
        reg_layout.addRow("Username:", self.reg_username)
        reg_layout.addRow("Email:", self.reg_email)
        reg_layout.addRow("Password:", self.reg_password)
        reg_layout.addRow(reg_button)
        reg_group.setLayout(reg_layout)

        # Authentication Group
        auth_group = QGroupBox("Authenticate User")
        auth_layout = QFormLayout()
        self.auth_username = QLineEdit()
        self.auth_password = QLineEdit()
        self.auth_password.setEchoMode(QLineEdit.EchoMode.Password)
        auth_button = QPushButton("Authenticate")
        auth_button.clicked.connect(self.authenticate_user)
        auth_layout.addRow("Username:", self.auth_username)
        auth_layout.addRow("Password:", self.auth_password)
        auth_layout.addRow(auth_button)
        auth_group.setLayout(auth_layout)
        
        layout.addWidget(reg_group)
        layout.addWidget(auth_group)
        return tab

    def create_music_tab(self):
        """Creates the Music Library tab with Add and Search forms."""
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Add Track Group
        add_group = QGroupBox("Add Track to Library")
        add_layout = QFormLayout()
        self.track_title = QLineEdit()
        self.track_artist = QLineEdit()
        self.track_album = QLineEdit()
        self.track_genre = QLineEdit()
        self.track_duration = QLineEdit()
        self.track_filepath = QLineEdit()
        add_button = QPushButton("Add Track")
        add_button.clicked.connect(self.add_track)
        add_layout.addRow("Title:", self.track_title)
        add_layout.addRow("Artist:", self.track_artist)
        add_layout.addRow("Album:", self.track_album)
        add_layout.addRow("Genre:", self.track_genre)
        add_layout.addRow("Duration (s):", self.track_duration)
        add_layout.addRow("File Path:", self.track_filepath)
        add_layout.addRow(add_button)
        add_group.setLayout(add_layout)
        
        # Search Track Group
        search_group = QGroupBox("Search Track by Title")
        search_layout = QFormLayout()
        self.search_title = QLineEdit()
        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_track)
        search_layout.addRow("Title:", self.search_title)
        search_layout.addRow(search_button)
        search_group.setLayout(search_layout)

        layout.addWidget(add_group)
        layout.addWidget(search_group)
        return tab

    def create_playlist_tab(self):
        """Creates the tab for playlists and ratings."""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Create Playlist Group
        pl_group = QGroupBox("Create Playlist")
        pl_layout = QFormLayout()
        self.pl_userid = QLineEdit()
        self.pl_name = QLineEdit()
        pl_button = QPushButton("Create")
        pl_button.clicked.connect(self.create_playlist)
        pl_layout.addRow("User ID:", self.pl_userid)
        pl_layout.addRow("Playlist Name:", self.pl_name)
        pl_layout.addRow(pl_button)
        pl_group.setLayout(pl_layout)

        # Rate Track Group
        rate_group = QGroupBox("Rate a Track")
        rate_layout = QFormLayout()
        self.rate_userid = QLineEdit()
        self.rate_trackid = QLineEdit()
        self.rate_rating = QLineEdit()
        rate_button = QPushButton("Rate")
        rate_button.clicked.connect(self.rate_track)
        rate_layout.addRow("User ID:", self.rate_userid)
        rate_layout.addRow("Track ID:", self.rate_trackid)
        rate_layout.addRow("Rating (1-5):", self.rate_rating)
        rate_layout.addRow(rate_button)
        rate_group.setLayout(rate_layout)

        layout.addWidget(pl_group)
        layout.addWidget(rate_group)
        return tab

    # --- Worker Thread Management ---
    def run_task(self, method_name, *args):
        self.thread = QThread()
        self.worker = Worker(self.client, method_name, *args)
        self.worker.moveToThread(self.thread)
        
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.update_results)
        self.worker.error.connect(self.show_error)
        
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        
        self.thread.start()
        self.results_area.setText("Sending request to server...")

    # --- Slot for successful results ---
    def update_results(self, result):
        self.results_area.setText(result)

    # --- Slot for errors ---
    def show_error(self, error_message):
        self.results_area.setText(f"Error: {error_message}")
        QMessageBox.warning(self, "Service Error", error_message)

    # --- Button Click Handlers ---
    def register_user(self):
        self.run_task('registerUser', self.reg_username.text(), self.reg_email.text(), self.reg_password.text())
        
    def authenticate_user(self):
        self.run_task('authenticateUser', self.auth_username.text(), self.auth_password.text())

    def add_track(self):
        try:
            duration = float(self.track_duration.text())
            self.run_task('addTrackToLibrary', self.track_title.text(), self.track_artist.text(), 
                          self.track_album.text(), self.track_genre.text(), duration, self.track_filepath.text())
        except ValueError:
            self.show_error("Duration must be a valid number.")

    def search_track(self):
        self.run_task('searchTrackByTitle', self.search_title.text())
        
    def create_playlist(self):
        try:
            user_id = int(self.pl_userid.text())
            self.run_task('createPlaylist', user_id, self.pl_name.text())
        except ValueError:
            self.show_error("User ID must be a valid integer.")
            
    def rate_track(self):
        try:
            user_id = int(self.rate_userid.text())
            track_id = int(self.rate_trackid.text())
            rating = int(self.rate_rating.text())
            self.run_task('rateTrack', user_id, track_id, rating)
        except ValueError:
            self.show_error("IDs and Rating must be valid integers.")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())