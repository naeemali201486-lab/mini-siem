from pathlib import Path
import json

LOG_FILE = Path(__file__).parent.parent / "data" / "security.log"
OUTPUT_FILE = Path(__file__).parent.parent / "data" / "events.json"


def collect():
    events = []

    for line in LOG_FILE.read_text().splitlines():
        parts = line.split()

        if len(parts) < 3:
            continue

        event = {
            "timestamp": parts[0],
            "level": parts[1],
            "event": parts[2],
            "details": {
                item.split("=", 1)[0]: item.split("=", 1)[1]
                for item in parts[3:]
                if "=" in item
            },
        }

        events.append(event)

    OUTPUT_FILE.write_text(
        json.dumps(events, indent=2)
    )

    print(f"Collected events: {len(events)}")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    collect()
