from pathlib import Path
import json

BASE = Path(__file__).parent.parent

FILES = {
    "Collector": BASE / "collector" / "collector.py",
    "Detector": BASE / "detection" / "detector.py",
    "Alert Manager": BASE / "alerts" / "manager.py",
    "Dashboard Server": BASE / "dashboard" / "server.py",
    "Dashboard UI": BASE / "dashboard" / "index.html",
    "Events": BASE / "data" / "events.json",
    "Alerts": BASE / "data" / "alerts.json",
    "Alert State": BASE / "data" / "alert_state.json",
}

print("=== MINI-SIEM HEALTH TEST ===")

passed = 0
failed = 0

for name, path in FILES.items():
    if path.exists():
        print(f"[PASS] {name}")
        passed += 1
    else:
        print(f"[FAIL] {name}")
        failed += 1

print()
print(f"Passed: {passed}")
print(f"Failed: {failed}")

# Validate JSON files
print("\n=== JSON VALIDATION ===")

for name in ["events.json", "alerts.json", "alert_state.json"]:
    path = BASE / "data" / name
    try:
        json.loads(path.read_text())
        print(f"[PASS] Valid JSON: {name}")
    except Exception as e:
        print(f"[FAIL] Invalid JSON: {name} -> {e}")
        failed += 1

print("\n=== FINAL STATUS ===")

if failed == 0:
    print("SYSTEM HEALTH: PASS")
else:
    print("SYSTEM HEALTH: CHECK REQUIRED")
