# Optional local preview: Python 3 only; no dependencies.
import http.server, socketserver, webbrowser, os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
class Server(socketserver.TCPServer):
    allow_reuse_address=True
with Server(('127.0.0.1', 8765), http.server.SimpleHTTPRequestHandler) as server:
    url='http://127.0.0.1:8765/'
    print('Preview:',url,'| Ctrl+C to stop')
    webbrowser.open(url)
    server.serve_forever()
