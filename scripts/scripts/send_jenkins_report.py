import json
import os
import sys
import requests

REPORT_PATH = os.path.join("artifacts", "test-report.json")
RECEIVER_URL = os.environ.get("REPORT_RECEIVER_URL", "http://host.docker.internal:5001/report")


def main():
    if not os.path.exists(REPORT_PATH):
        print(f"ERROR: Report file not found at {REPORT_PATH}", file=sys.stderr)
        sys.exit(1)

    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        report_data = json.load(f)

    print(f"Sending test report to {RECEIVER_URL} ...")
    try:
        response = requests.post(RECEIVER_URL, json=report_data, timeout=15)
        response.raise_for_status()
        print(f"Report delivered successfully! HTTP {response.status_code}")
        print(response.text)
    except requests.RequestException as exc:
        print(f"ERROR: Failed to send report to {RECEIVER_URL}: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
    