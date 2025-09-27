# music_library_service/README.md

# Online Music Library SOAP Web Service

This project is a SOAP-based web service for managing an online music library, developed in Python. It provides a comprehensive set of operations for user management, music cataloging, and playlist creation.

## Key Features

-   **User Management**: User registration and JWT-based authentication.
-   **Music Catalog**: Add, search, update, and delete music tracks.
-   **Playlists**: Create and manage personal user playlists.
-   **Ratings**: Users can rate tracks.
-   **SOAP Protocol**: All operations are exposed via a SOAP API.
-   **WSDL**: A complete Web Services Description Language (WSDL) file is available for service discovery.
-   **XML Schemas**: Data is validated against XSD schemas to ensure integrity.

## Tech Stack

-   **Backend**: Python, Flask
-   **SOAP Framework**: Spyne
-   **Database**: SQLAlchemy ORM with SQLite (can be swapped for PostgreSQL)
-   **Security**: Bcrypt for password hashing, JWT for session management.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd music_library_service
    ```
2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Initialize the database:**
    ```bash
    python app.py initdb
    ```
5.  **Run the service:**
    ```bash
    python app.py
    ```

The service will be available at `http://127.0.0.1:5000/`. The WSDL file can be accessed at `http://127.0.0.1:5000/?wsdl`.