import http.server
import socketserver
import webbrowser
import threading
import time
from datetime import datetime

PORT = 8001

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        """Custom logging to show timestamp and request details"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {format % args}")
    
    def end_headers(self):
        """Add custom headers for better testing"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        super().end_headers()

def open_browser():
    """Open browser after server starts"""
    time.sleep(1)  # Give server time to start
    webbrowser.open(f'http://localhost:{PORT}')

print("QA Testing HTTP Server")
print("=" * 40)
print(f"Server starting on port {PORT}")
print(f"URL: http://localhost:{PORT}")
print("Press Ctrl+C to stop the server")
print()

# Start browser in background
threading.Thread(target=open_browser, daemon=True).start()

with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
    print(f"Server running at http://localhost:{PORT}")
    print("Request logs will appear below:")
    print("-" * 40)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n" + "=" * 40)
        print("Server stopped by user")
        print("Thanks for using the QA Testing Server!")