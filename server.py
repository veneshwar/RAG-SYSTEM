"""
Simple web server for the RAG system frontend
"""

import os
import json
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler
import requests
from urllib.parse import urlparse


class RAGWebHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(__file__), **kwargs)
    
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        return super().do_GET()
    
    def do_POST(self):
        """Handle API requests from the frontend"""
        if self.path.startswith('/api/'):
            self.handle_api_request()
        else:
            self.send_error(404)
    
    def handle_api_request(self):
        """Handle API requests and proxy them to the RAG backend"""
        try:
            # Get request data
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            # Parse the path
            parsed_url = urlparse(self.path)
            api_path = parsed_url.path
            
            # Determine backend URL
            backend_url = f"http://localhost:8000{api_path}"
            
            # Make request to backend
            headers = dict(self.headers)
            headers.pop('Host', None)  # Remove host header
            
            if self.path.startswith('/api/v1/query/'):
                response = requests.post(
                    backend_url,
                    data=post_data,
                    headers=headers,
                    timeout=30
                )
            elif self.path.startswith('/api/v1/ingest/'):
                response = requests.post(
                    backend_url,
                    data=post_data,
                    headers=headers,
                    timeout=30
                )
            else:
                response = requests.get(backend_url, headers=headers, timeout=30)
            
            # Send response back to client
            self.send_response(response.status_code)
            for header, value in response.headers.items():
                if header.lower() not in ['content-length', 'transfer-encoding']:
                    self.send_header(header, value)
            self.send_header('Content-Length', str(len(response.content)))
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
            self.end_headers()
            self.wfile.write(response.content)
            
        except Exception as e:
            self.send_error(500, f"Proxy error: {str(e)}")
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()


def run_web_server():
    """Run the web server"""
    port = 3000
    server_address = ('', port)
    httpd = HTTPServer(server_address, RAGWebHandler)
    
    print(f"RAG Web Interface running on http://localhost:{port}")
    print(f"Dashboard: http://localhost:{port}")
    print(f"Backend API: http://localhost:8000")
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        httpd.server_close()


if __name__ == "__main__":
    run_web_server()
