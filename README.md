# Music Library SOAP Service

A comprehensive SOAP web service for managing music libraries, users, tracks, and playlists.

## Features

- **User Management**: User registration, authentication, and session management
- **Track Management**: Add, search, and retrieve music tracks with metadata
- **Playlist Management**: Create, modify, and manage music playlists
- **SOAP Interface**: Full SOAP web service with WSDL definition
- **XML Schema Validation**: Structured data validation using XSD schemas

## Project Structure

```
music_library_service/
├── app.py                 # Main SOAP service application
├── models/                # Data models
│   ├── __init__.py
│   ├── user.py           # User model
│   ├── track.py          # Track model
│   └── playlist.py       # Playlist model
├── services/              # Business logic services
│   ├── __init__.py
│   ├── music_service.py  # Core music library operations
│   └── auth_service.py   # Authentication and authorization
├── schemas/               # XML Schema definitions
│   ├── track.xsd         # Track XML schema
│   ├── user.xsd          # User XML schema
│   └── playlist.xsd      # Playlist XML schema
├── wsdl/                  # WSDL service description
│   └── music_service.wsdl # Main service WSDL
├── tests/                 # Unit and integration tests
│   ├── test_service.py   # Service unit tests
│   └── test_client.py    # SOAP client tests
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation

1. **Clone or create the project directory**:
   ```bash
   mkdir music_library_service
   cd music_library_service
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Starting the SOAP Service

```bash
python app.py
```

The service will start on `http://localhost:8000` with the WSDL available at `http://localhost:8000?wsdl`.

### SOAP Operations

The service provides the following SOAP operations:

#### User Operations
- `RegisterUser`: Register a new user
- `AuthenticateUser`: Authenticate user and get session token
- `GetUser`: Retrieve user information

#### Track Operations
- `AddTrack`: Add a new music track
- `GetTrack`: Retrieve track information
- `SearchTracks`: Search tracks by various criteria

#### Playlist Operations
- `CreatePlaylist`: Create a new playlist
- `GetPlaylist`: Retrieve playlist information
- `GetUserPlaylists`: Get all playlists for a user
- `AddTrackToPlaylist`: Add a track to a playlist
- `RemoveTrackFromPlaylist`: Remove a track from a playlist

### Example SOAP Request

```xml
<?xml version="1.0" encoding="UTF-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
               xmlns:tns="http://music.library.service"
               xmlns:track="http://music.library.service/schema/track">
    <soap:Header/>
    <soap:Body>
        <tns:SearchTracks>
            <track:trackSearchRequest>
                <track:query>rock music</track:query>
                <track:limit>10</track:limit>
                <track:searchBy>all</track:searchBy>
            </track:trackSearchRequest>
        </tns:SearchTracks>
    </soap:Body>
</soap:Envelope>
```

## Testing

### Run Unit Tests

```bash
python -m pytest tests/test_service.py -v
```

### Run SOAP Client Tests

```bash
python -m pytest tests/test_client.py -v
```

### Run All Tests

```bash
python -m pytest tests/ -v
```

## Data Models

### User Model
- `id`: Unique user identifier
- `username`: Unique username
- `email`: User email address
- `first_name`: User's first name
- `last_name`: User's last name
- `created_at`: Account creation timestamp
- `last_login`: Last login timestamp
- `is_active`: Account status

### Track Model
- `id`: Unique track identifier
- `title`: Track title
- `artist`: Artist name
- `album`: Album name
- `genre`: Music genre
- `duration`: Track duration
- `file_path`: Path to audio file
- `file_size`: File size in bytes
- `bit_rate`: Audio bit rate
- `sample_rate`: Audio sample rate
- `created_at`: Track creation timestamp
- `is_available`: Availability status

### Playlist Model
- `id`: Unique playlist identifier
- `name`: Playlist name
- `description`: Playlist description
- `user_id`: Owner user ID
- `track_ids`: List of track IDs
- `is_public`: Public visibility flag
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Development

### Adding New Operations

1. Define the operation in the WSDL file (`wsdl/music_service.wsdl`)
2. Add corresponding XML schema elements if needed
3. Implement the operation in the main service class (`app.py`)
4. Add business logic to appropriate service class
5. Write unit tests for the new functionality

### Database Integration

The current implementation uses in-memory storage for simplicity. For production use:

1. Uncomment database dependencies in `requirements.txt`
2. Implement database models using SQLAlchemy or similar ORM
3. Update service classes to use database operations
4. Add database connection configuration

## API Documentation

The complete API documentation is available through the WSDL file at:
`http://localhost:8000?wsdl`

## Security Considerations

- **Authentication**: Implement proper token-based authentication
- **Authorization**: Add role-based access control
- **Input Validation**: Validate all SOAP inputs against XSD schemas
- **Rate Limiting**: Implement rate limiting for production use
- **HTTPS**: Use HTTPS in production environments

## Performance Optimization

- **Caching**: Implement caching for frequently accessed data
- **Database Indexing**: Add proper database indexes
- **Connection Pooling**: Use connection pooling for database operations
- **Asynchronous Processing**: Consider async operations for heavy tasks

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For support and questions, please create an issue in the project repository.