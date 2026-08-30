from pathlib import Path
import json

BASE = Path(__file__).parent.parent
INPUT_FILE = BASE / "data" / "events.json"
OUTPUT_FILE = BASE / "data" / "alerts.json"


RULES = {
    "auth_failure": {
        "severity": "MEDIUM",
        "description": "Authentication failure detected",
    },
    "rate_limit": {
        "severity": "LOW",
        "description": "Rate limit event detected",
    },
    "unsupported_method": {
        "severity": "LOW",
        "description": "Unsupported HTTP method detected",
    },
    "html_input_detected": {
        "severity": "MEDIUM",
        "description": "HTML-sensitive input detected in local training endpoint",
    },
}


def detect():
    events = json.loads(INPUT_FILE.read_text())
    alerts = []

    for event in events:
        rule = RULES.get(event["event"])

        if not rule:
            continue

        alerts.append({
            "timestamp": event["timestamp"],
            "event": event["event"],
            "severity": rule["severity"],
            "description": rule["description"],
            "details": event["details"],
        })

    OUTPUT_FILE.write_text(json.dumps(alerts, indent=2))

    print(f"Events analyzed: {len(events)}")
    print(f"Alerts generated: {len(alerts)}")


if __name__ == "__main__":
    detect()
