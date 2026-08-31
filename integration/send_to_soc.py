from pathlib import Path
import json
import urllib.request
import urllib.error
from datetime import datetime

BASE = Path(__file__).parent.parent
ALERTS = BASE / "data" / "alerts.json"
SOC_URL = "http://127.0.0.1:9200/api/incidents"

if not ALERTS.exists():
    raise SystemExit("alerts.json not found. Run detector first.")

alerts = json.loads(ALERTS.read_text())

created = 0
skipped = 0
failed = 0

print("=== MINI-SIEM → SOC INCIDENT BRIDGE ===")

# Get existing SOC incidents
try:
    with urllib.request.urlopen(SOC_URL, timeout=5) as response:
        existing_incidents = json.loads(
            response.read().decode("utf-8")
        )
except Exception as e:
    raise SystemExit(f"Cannot read SOC incidents: {e}")

for alert in alerts:

    if alert.get("severity") not in {"MEDIUM", "HIGH", "CRITICAL"}:
        continue

    event = alert.get("event")
    timestamp = alert.get("timestamp")

    # Deduplication:
    # same event + same timestamp = already processed
    duplicate = any(
        incident.get("source") == "mini-siem"
        and event in incident.get("description", "")
        and timestamp == incident.get("created")
        for incident in existing_incidents
    )

    if duplicate:
        print(f"[SKIP] Duplicate alert: {event}")
        skipped += 1
        continue

    incident = {
        "title": alert.get(
            "description",
            "Security alert"
        ),
        "severity": alert.get(
            "severity",
            "MEDIUM"
        ),
        "source": "mini-siem",
        "description": (
            f"Event: {event}. "
            f"Details: {json.dumps(alert.get('details', {}))}"
        ),
        "created": timestamp or datetime.now().astimezone().isoformat()
    }

    data = json.dumps(incident).encode("utf-8")

    request = urllib.request.Request(
        SOC_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            body = json.loads(
                response.read().decode("utf-8")
            )

        if response.status == 201:
            print(
                f"[CREATED] {event} "
                f"→ Incident #{body.get('id')}"
            )
            created += 1

            # Keep local copy updated so multiple alerts
            # in one run can also be deduplicated.
            existing_incidents.append(body)

        else:
            print(
                f"[FAILED] {event} "
                f"→ HTTP {response.status}"
            )
            failed += 1

    except urllib.error.HTTPError as e:
        print(f"[FAILED] {event} → HTTP {e.code}")
        failed += 1

    except Exception as e:
        print(f"[FAILED] {event} → {e}")
        failed += 1

print()
print("=== FINAL RESULT ===")
print(f"Created: {created}")
print(f"Skipped: {skipped}")
print(f"Failed: {failed}")
