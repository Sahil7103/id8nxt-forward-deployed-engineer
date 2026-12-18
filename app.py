from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
from src.processor import process_dataset

ROOT = Path(__file__).resolve().parent

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/results":
            payload = json.dumps(process_dataset(ROOT / "data/sample_inbox.json")).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        else:
            if self.path == "/":
                self.path = "/web/index.html"
            return super().do_GET()

    def translate_path(self, path):
        translated = super().translate_path(path)
        return translated.replace(str(Path.cwd()), str(ROOT))

if __name__ == "__main__":
    os.chdir(ROOT)
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8000"))
    print(f"Dashboard running on port {port}")
    ThreadingHTTPServer((host, port), Handler).serve_forever()
