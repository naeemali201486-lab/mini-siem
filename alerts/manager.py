from pathlib import Path
import json

BASE = Path(__file__).parent.parent
INPUT_FILE = BASE / "data" / "alerts.json"
OUTPUT_FILE = BASE / "data" / "alert_state.json"


def initialize():
    alerts = json.loads(INPUT_FILE.read_text())

    managed = []

    for index, alert in enumerate(alerts, start=1):
        managed.append({
            "id": index,
            "timestamp": alert["timestamp"],
            "event": alert["event"],
            "severity": alert["severity"],
            "description": alert["description"],
            "details": alert["details"],
            "status": "OPEN",
        })

    OUTPUT_FILE.write_text(json.dumps(managed, indent=2))

    print(f"Alerts managed: {len(managed)}")
    print("Initial status: OPEN")


if __name__ == "__main__":
    initialize()
