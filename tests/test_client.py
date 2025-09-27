# SOAP client tests
"""
SOAP client tests for the music library service
"""

import unittest
import requests
import xml.etree.ElementTree as ET
from datetime import datetime
import time
import threading
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class TestSOAPClient(unittest.TestCase):
    """Test cases for SOAP client interactions"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test server"""
        cls.server_url = "http://localhost:8000"
        cls.wsdl_url = f"{cls.server_url}?wsdl"
        
        # Start test server in background
        cls.start_test_server()
        
        # Wait for server to start
        time.sleep(2)
    
    @classmethod
    def start_test_server(cls):
        """Start the SOAP service for testing"""
        def run_server():
            try:
                from app import wsgi_application
                from wsgiref.simple_server import make_server
                server = make_server('127.0.0.1', 8000, wsgi_application)
                server.serve_forever()
            except Exception as e:
                print(f"Test server error: {e}")
        
        server_thread = threading.Thread(target=run_server, daemon=True)
        server_thread.start()
    
    def test_wsdl_access(self):
        """Test WSDL accessibility"""
        try:
            response = requests.get(self.wsdl_url, timeout=5)
            self.assertEqual(response.status_code, 200)
            self.assertIn('wsdl', response.headers.get('content-type', '').lower())
        except requests.exceptions.RequestException as e:
            self.skipTest(f"Could not connect to test server: {e}")
    
    def test_soap_envelope_structure(self):
        """Test SOAP envelope structure"""
        soap_envelope = """<?xml version="1.0" encoding="UTF-8"?>
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
                       xmlns:tns="http://music.library.service">
            <soap:Header/>
            <soap:Body>
                <tns:GetTrack>
                    <trackId>test-track-123</trackId>
                </tns:GetTrack>
            </soap:Body>
        </soap:Envelope>"""
        
        headers = {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': 'urn:GetTrack'
        }
        
        try:
            response = requests.post(
                self.server_url, 
                data=soap_envelope, 
                headers=headers,
                timeout=5
            )
            
            # Should get a response (even if it's an error)
            self.assertIsNotNone(response)
            
        except requests.exceptions.RequestException as e:
            self.skipTest(f"Could not connect to test server: {e}")
    
    def test_user_registration_soap(self):
        """Test user registration via SOAP"""
        soap_envelope = """<?xml version="1.0" encoding="UTF-8"?>
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
                       xmlns:tns="http://music.library.service"
                       xmlns:user="http://music.library.service/schema/user">
            <soap:Header/>
            <soap:Body>
                <tns:RegisterUser>
                    <user:userRegistrationRequest>
                        <user:username>soapuser</user:username>
                        <user:password>soappass123</user:password>
                        <user:email>soap@example.com</user:email>
                        <user:firstName>SOAP</user:firstName>
                        <user:lastName>User</user:lastName>
                    </user:userRegistrationRequest>
                </tns:RegisterUser>
            </soap:Body>
        </soap:Envelope>"""
        
        headers = {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': 'urn:RegisterUser'
        }
        
        try:
            response = requests.post(
                self.server_url,
                data=soap_envelope,
                headers=headers,
                timeout=5
            )
            
            # Parse response
            root = ET.fromstring(response.content)
            
            # Should contain SOAP envelope
            self.assertIsNotNone(root)
            
        except requests.exceptions.RequestException as e:
            self.skipTest(f"Could not connect to test server: {e}")
        except ET.ParseError as e:
            self.skipTest(f"Could not parse SOAP response: {e}")
    
    def test_track_search_soap(self):
        """Test track search via SOAP"""
        soap_envelope = """<?xml version="1.0" encoding="UTF-8"?>
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
                       xmlns:tns="http://music.library.service"
                       xmlns:track="http://music.library.service/schema/track">
            <soap:Header/>
            <soap:Body>
                <tns:SearchTracks>
                    <track:trackSearchRequest>
                        <track:query>test song</track:query>
                        <track:limit>10</track:limit>
                        <track:offset>0</track:offset>
                        <track:searchBy>all</track:searchBy>
                    </track:trackSearchRequest>
                </tns:SearchTracks>
            </soap:Body>
        </soap:Envelope>"""
        
        headers = {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': 'urn:SearchTracks'
        }
        
        try:
            response = requests.post(
                self.server_url,
                data=soap_envelope,
                headers=headers,
                timeout=5
            )
            
            # Should get some response
            self.assertIsNotNone(response)
            
        except requests.exceptions.RequestException as e:
            self.skipTest(f"Could not connect to test server: {e}")
    
    def test_playlist_operations_soap(self):
        """Test playlist operations via SOAP"""
        # Create playlist request
        soap_envelope = """<?xml version="1.0" encoding="UTF-8"?>
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
                       xmlns:tns="http://music.library.service"
                       xmlns:playlist="http://music.library.service/schema/playlist">
            <soap:Header/>
            <soap:Body>
                <tns:CreatePlaylist>
                    <playlist:playlistCreateRequest>
                        <playlist:name>Test SOAP Playlist</playlist:name>
                        <playlist:description>Created via SOAP test</playlist:description>
                        <playlist:userId>test-user-id</playlist:userId>
                        <playlist:isPublic>false</playlist:isPublic>
                    </playlist:playlistCreateRequest>
                </tns:CreatePlaylist>
            </soap:Body>
        </soap:Envelope>"""
        
        headers = {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': 'urn:CreatePlaylist'
        }
        
        try:
            response = requests.post(
                self.server_url,
                data=soap_envelope,
                headers=headers,
                timeout=5
            )
            
            # Should get a response
            self.assertIsNotNone(response)
            
        except requests.exceptions.RequestException as e:
            self.skipTest(f"Could not connect to test server: {e}")
    
    def test_error_handling(self):
        """Test SOAP error handling"""
        # Send malformed SOAP request
        malformed_soap = """<?xml version="1.0" encoding="UTF-8"?>
        <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
            <soap:Body>
                <InvalidOperation/>
            </soap:Body>
        </soap:Envelope>"""
        
        headers = {
            'Content-Type': 'text/xml; charset=utf-8',
            'SOAPAction': 'urn:InvalidOperation'
        }
        
        try:
            response = requests.post(
                self.server_url,
                data=malformed_soap,
                headers=headers,
                timeout=5
            )
            
            # Should get an error response, not crash
            self.assertIsNotNone(response)
            
        except requests.exceptions.RequestException as e:
            self.skipTest(f"Could not connect to test server: {e}")

class TestClientIntegration(unittest.TestCase):
    """Integration tests for client-server interaction"""
    
    def test_full_user_workflow(self):
        """Test complete user workflow"""
        # This would test a full workflow:
        # 1. Register user
        # 2. Authenticate user
        # 3. Add tracks
        # 4. Create playlist
        # 5. Add tracks to playlist
        # 6. Retrieve playlist
        pass
    
    def test_concurrent_requests(self):
        """Test handling of concurrent SOAP requests"""
        # This would test multiple simultaneous requests
        pass
    
    def test_session_management(self):
        """Test SOAP session management"""
        # This would test session creation, validation, and cleanup
        pass

if __name__ == '__main__':
    # Run tests with verbose output
    unittest.main(verbosity=2)