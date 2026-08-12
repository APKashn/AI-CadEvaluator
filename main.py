import http.server
import socketserver

# Set the port number
PORT = 8000

# Create the server handler
Handler = http.server.SimpleHTTPRequestHandler

# Start the server
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Server successfully running at http://localhost:{PORT}")
    print("Press Ctrl+C in this window to stop the server.")
    httpd.serve_forever()

