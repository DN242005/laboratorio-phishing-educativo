import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("EDU_DB_PATH", str(BASE_DIR / "events.sqlite3")))
HOST = "127.0.0.1"
PORT = 8000
ALLOWED_EVENTS = {
    "message_opened",
    "demo_page_viewed",
    "debrief_opened",
}
STATIC_FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/styles.css": ("styles.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}


@contextmanager
def connect_db():
    connection = sqlite3.connect(DB_PATH)
    try:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS event_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT NOT NULL CHECK (
                        event_type IN (
                            'message_opened',
                            'demo_page_viewed',
                            'debrief_opened'
                        )
                    ),
                    created_at TEXT NOT NULL
                )
                """
            )
            yield connection
    finally:
        connection.close()


class DemoHandler(BaseHTTPRequestHandler):
    def send_body(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; style-src 'self'; script-src 'self'; "
            "connect-src 'self'; img-src 'self' data:; object-src 'none'; "
            "base-uri 'none'; frame-ancestors 'none'; form-action 'none'",
        )
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_body(status, "application/json; charset=utf-8", body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/summary":
            with connect_db() as connection:
                rows = connection.execute(
                    "SELECT event_type, COUNT(*) FROM event_log GROUP BY event_type"
                ).fetchall()
            counts = {event: count for event, count in rows}
            total = sum(counts.values())
            self.send_json(200, {"counts": counts, "total": total})
            return

        static_file = STATIC_FILES.get(path)
        if static_file is None:
            self.send_body(404, "text/plain; charset=utf-8", b"No encontrado")
            return

        filename, content_type = static_file
        body = (BASE_DIR / filename).read_bytes()
        self.send_body(200, content_type, body)

    def do_POST(self):
        if urlparse(self.path).path != "/api/event":
            self.send_json(404, {"error": "Ruta no encontrada"})
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"error": "Longitud de solicitud no válida"})
            return

        if content_length < 1 or content_length > 512:
            self.send_json(413, {"error": "Solicitud vacía o demasiado grande"})
            return

        try:
            payload = json.loads(self.rfile.read(content_length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "JSON no válido"})
            return

        if (
            not isinstance(payload, dict)
            or set(payload) != {"event_type"}
            or not isinstance(payload["event_type"], str)
            or payload["event_type"] not in ALLOWED_EVENTS
        ):
            self.send_json(400, {"error": "Evento no permitido"})
            return

        created_at = datetime.now(timezone.utc).isoformat()
        with connect_db() as connection:
            connection.execute(
                "INSERT INTO event_log (event_type, created_at) VALUES (?, ?)",
                (payload["event_type"], created_at),
            )
        self.send_json(201, {"saved": True})

    def log_message(self, _format, *_args):
        return


if __name__ == "__main__":
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connect_db():
        pass
    print("Demo local: http://127.0.0.1:8000")
    print("Solo escucha en localhost. Ctrl+C para terminar.")
    HTTPServer((HOST, PORT), DemoHandler).serve_forever()
