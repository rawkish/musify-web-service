// music_library_service/frontend/script.js

const SOAP_ENDPOINT = 'http://127.0.0.1:5000/';
const TNS = 'music.library.service';

// --- Helper Function to Call the SOAP Service ---
async function callSoapService(methodName, params) {
    const responseArea = document.getElementById('responseArea');
    responseArea.textContent = 'Sending request...';

    // Construct the XML parameters string
    let paramsXml = '';
    for (const key in params) {
        paramsXml += `<${key}>${params[key]}</${key}>`;
    }

    // Construct the full SOAP envelope
    const soapEnvelope = `
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tns="${TNS}">
            <soap:Body>
                <tns:${methodName}>
                    ${paramsXml}
                </tns:${methodName}>
            </soap:Body>
        </soap:Envelope>
    `;

    try {
        const response = await fetch(SOAP_ENDPOINT, {
            method: 'POST',
            headers: {
                'Content-Type': 'text/xml; charset=utf-8',
                'SOAPAction': `"${methodName}"`
            },
            body: soapEnvelope
        });

        const textResponse = await response.text();
        
        // Basic XML parsing to get the result string
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(textResponse, "text/xml");
        const resultNode = xmlDoc.getElementsByTagName(methodName + "Result")[0];
        
        if (resultNode) {
            responseArea.textContent = resultNode.textContent;
        } else {
            // Fallback for list results
            const items = xmlDoc.getElementsByTagName('string');
            let resultText = '';
            for(let i = 0; i < items.length; i++) {
                resultText += items[i].textContent + '\n';
            }
            responseArea.textContent = resultText || "Could not parse response. See console for details.";
        }

    } catch (error) {
        responseArea.textContent = 'Error: ' + error.message;
        console.error('SOAP Request Error:', error);
    }
}

// --- Functions for each form ---

function registerUser() {
    const params = {
        username: document.getElementById('regUsername').value,
        email: document.getElementById('regEmail').value,
        password: document.getElementById('regPassword').value
    };
    callSoapService('registerUser', params);
}

function authenticateUser() {
    const params = {
        username: document.getElementById('authUsername').value,
        password: document.getElementById('authPassword').value
    };
    callSoapService('authenticateUser', params);
}

function addTrack() {
    const params = {
        title: document.getElementById('trackTitle').value,
        artist: document.getElementById('trackArtist').value,
        album: document.getElementById('trackAlbum').value,
        genre: document.getElementById('trackGenre').value,
        duration: parseFloat(document.getElementById('trackDuration').value),
        file_path: document.getElementById('trackFilePath').value
    };
    callSoapService('addTrackToLibrary', params);
}

function searchTracks() {
    const params = {
        title: document.getElementById('searchTitle').value,
        limit: 10,
        offset: 0
    };
    callSoapService('searchTrackByTitle', params);
}

function createPlaylist() {
    const params = {
        user_id: parseInt(document.getElementById('playlistUserId').value),
        playlist_name: document.getElementById('playlistName').value
    };
    callSoapService('createPlaylist', params);
}

function rateTrack() {
    const params = {
        user_id: parseInt(document.getElementById('rateUserId').value),
        track_id: parseInt(document.getElementById('rateTrackId').value),
        rating: parseInt(document.getElementById('rating').value)
    };
    callSoapService('rateTrack', params);
}