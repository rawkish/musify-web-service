# music_library_service/tests/test_client.py

from suds.client import Client

# The URL where the SOAP service is running
WSDL_URL = 'http://127.0.0.1:5000/?wsdl'

def run_tests():
    try:
        # Create a SOAP client
        client = Client(WSDL_URL)
        print("Successfully created SOAP client.")
        print("Available service methods:", client)

        # --- Test registerUser ---
        print("\nTesting 'registerUser'...")
        username = "clientuser"
        email = "client@example.com"
        password = "securepassword"
        result = client.service.registerUser(username, email, password)
        print("Response:", result)
        assert "created successfully" in result

        # --- Test authenticateUser ---
        print("\nTesting 'authenticateUser'...")
        result = client.service.authenticateUser(username, password)
        print("Response (Token):", result)
        assert len(result) > 20  # A JWT is a long string

        # --- Test addTrackToLibrary ---
        print("\nTesting 'addTrackToLibrary'...")
        result = client.service.addTrackToLibrary(
            title="Bohemian Rhapsody",
            artist="Queen",
            album="A Night at the Opera",
            genre="Rock",
            duration=355.0,
            file_path="/media/music/queen/bohemian_rhapsody.mp3"
        )
        print("Response:", result)
        assert "added with ID" in result

        print("\nAll client tests passed!")

    except Exception as e:
        print(f"\nAn error occurred during client testing: {e}")

if __name__ == '__main__':
    print("--- Running SOAP Client Test ---")
    print(f"Make sure the service is running at {WSDL_URL.replace('?wsdl', '')}")
    input("Press Enter to start the test...")
    run_tests()