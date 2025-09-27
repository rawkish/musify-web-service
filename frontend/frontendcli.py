# music_library_service/frontend_cli.py

from suds.client import Client
from suds import WebFault
import getpass

# The WSDL URL of your running SOAP service
WSDL_URL = 'http://127.0.0.1:5000/?wsdl'

def print_menu():
    """Displays the main menu to the user."""
    print("\n--- Music Library CLI ---")
    print("1. Register a New User")
    print("2. Authenticate a User")
    print("3. Add a Track to Library")
    print("4. Search for a Track by Title")
    print("5. Create a Playlist")
    print("6. Rate a Track")
    print("0. Exit")
    return input("Enter your choice: ")

def register_user(client):
    """Handles user registration."""
    print("\n--- Register a New User ---")
    username = input("Enter username: ")
    email = input("Enter email: ")
    password = getpass.getpass("Enter password: ")
    result = client.service.registerUser(username, email, password)
    print("\n✅ Server Response:", result)

def authenticate_user(client):
    """Handles user authentication."""
    print("\n--- Authenticate User ---")
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")
    result = client.service.authenticateUser(username, password)
    print("\n✅ Server Response (Your Token):", result)

def add_track(client):
    """Handles adding a new track."""
    print("\n--- Add a New Track ---")
    title = input("Enter title: ")
    artist = input("Enter artist: ")
    album = input("Enter album: ")
    genre = input("Enter genre: ")
    duration = float(input("Enter duration (in seconds): "))
    file_path = input("Enter file path (e.g., /music/song.mp3): ")
    result = client.service.addTrackToLibrary(title, artist, album, genre, duration, file_path)
    print("\n✅ Server Response:", result)

def search_track(client):
    """Handles searching for tracks."""
    print("\n--- Search for a Track ---")
    title = input("Enter title to search for: ")
    results = client.service.searchTrackByTitle(title)
    if not results or not results[0]:
        print("\n❌ No tracks found.")
        return
    
    print("\n✅ Search Results:")
    for track in results[0]:
        print(f"- {track}")

def create_playlist(client):
    """Handles creating a playlist."""
    print("\n--- Create a Playlist ---")
    user_id = int(input("Enter your User ID: "))
    playlist_name = input("Enter the new playlist name: ")
    result = client.service.createPlaylist(user_id, playlist_name)
    print("\n✅ Server Response:", result)

def rate_track(client):
    """Handles rating a track."""
    print("\n--- Rate a Track ---")
    user_id = int(input("Enter your User ID: "))
    track_id = int(input("Enter the Track ID to rate: "))
    rating = int(input("Enter your rating (1-5): "))
    result = client.service.rateTrack(user_id, track_id, rating)
    print("\n✅ Server Response:", result)

def main():
    """Main function to run the CLI frontend."""
    try:
        # Initialize the suds client
        print("Connecting to the SOAP service...")
        client = Client(WSDL_URL)
        print("Connection successful!")
    except Exception as e:
        print("\n❌ FATAL ERROR: Could not connect to the SOAP service.")
        print("Please ensure the backend server ('app.py') is running.")
        print(f"Details: {e}")
        return

    while True:
        choice = print_menu()
        try:
            if choice == '1':
                register_user(client)
            elif choice == '2':
                authenticate_user(client)
            elif choice == '3':
                add_track(client)
            elif choice == '4':
                search_track(client)
            elif choice == '5':
                create_playlist(client)
            elif choice == '6':
                rate_track(client)
            elif choice == '0':
                print("Exiting. Goodbye!")
                break
            else:
                print("\n❌ Invalid choice. Please try again.")
        
        except WebFault as e:
            print(f"\n❌ SOAP Error: {e.fault.faultstring}")
        except ValueError:
            print("\n❌ Invalid input. Please enter a valid number where required.")
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()