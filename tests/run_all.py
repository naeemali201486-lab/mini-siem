from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).parent.parent

STEPS = [
    ("Event Collector", ["python", "collector/collector.py"]),
    ("Detection Engine", ["python", "detection/detector.py"]),
    ("Alert Manager", ["python", "alerts/manager.py"]),
    ("Health Test", ["python", "tests/health_test.py"]),
]

print("=== MINI-SIEM FULL TEST RUN ===")

failed = 0

for name, command in STEPS:
    print(f"\n--- {name} ---")

    result = subprocess.run(
        command,
        cwd=BASE,
        text=True
    )

    if result.returncode == 0:
        print(f"[PASS] {name}")
    else:
        print(f"[FAIL] {name}")
        failed += 1

print("\n=== FINAL RESULT ===")

if failed == 0:
    print("ALL MINI-SIEM TESTS: PASS")
    sys.exit(0)
else:
    print(f"FAILED TESTS: {failed}")
    sys.exit(1)
