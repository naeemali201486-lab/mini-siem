from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json

BASE = Path(__file__).parent.parent
DASHBOARD = BASE / "dashboard" / "index.html"
EVENTS = BASE / "data" / "events.json"
ALERTS = BASE / "data" / "alert_state.json"

VALID_STATUS = {"OPEN", "ACKNOWLEDGED", "CLOSED"}


def load_json(path):
    if not path.exists():
        return []
    return json.loads(path.read_text())


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2))


class Handler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        body = json.dumps(data, indent=2).encode()

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_html(self):
        body = DASHBOARD.read_bytes()

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send_html()

        elif self.path == "/api/health":
            self.send_json({
                "status": "ok",
                "service": "mini-siem"
            })

        elif self.path == "/api/events":
            self.send_json(load_json(EVENTS))

        elif self.path == "/api/alerts":
            self.send_json(load_json(ALERTS))

        else:
            self.send_json({"error": "Not found"}, 404)

    def do_POST(self):
        if not self.path.startswith("/api/alerts/"):
            self.send_json({"error": "Not found"}, 404)
            return

        parts = self.path.strip("/").split("/")

        if len(parts) != 4 or parts[0] != "api" or parts[1] != "alerts":
            self.send_json({"error": "Invalid alert endpoint"}, 400)
            return

        try:
            alert_id = int(parts[2])
        except ValueError:
            self.send_json({"error": "Invalid alert ID"}, 400)
            return

        if parts[3] != "status":
            self.send_json({"error": "Invalid endpoint"}, 400)
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        try:
            data = json.loads(body.decode() or "{}")
        except json.JSONDecodeError:
            self.send_json({"error": "Invalid JSON"}, 400)
            return

        new_status = data.get("status")

        if new_status not in VALID_STATUS:
            self.send_json({
                "error": "Invalid status",
                "allowed": sorted(VALID_STATUS)
            }, 400)
            return

        alerts = load_json(ALERTS)

        for alert in alerts:
            if alert["id"] == alert_id:
                alert["status"] = new_status
                save_json(ALERTS, alerts)
                self.send_json(alert)
                return

        self.send_json({"error": "Alert not found"}, 404)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 9100), Handler)
    print("Mini-SIEM Dashboard: http://127.0.0.1:9100")
    server.serve_forever()
