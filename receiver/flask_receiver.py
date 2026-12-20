import json
import os
from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LATEST_REPORT_PATH = os.path.join(BASE_DIR, "test-report.json")
HISTORY_DIR = os.path.join(BASE_DIR, "received_reports")
os.makedirs(HISTORY_DIR, exist_ok=True)


@app.route("/health", methods=["GET"])
def health():
    return jsonify(
        {
            "status": "running",
            "receiver": "CSC418 Jenkins Local Flask Report Receiver (FA23-BSE-039)",
            "endpoint": "/report",
            "reportFile": LATEST_REPORT_PATH,
        }
    ), 200


@app.route("/report", methods=["POST"])
def receive_report():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({"error": "Invalid or empty JSON payload"}), 400

    payload["receivedAt"] = datetime.now(timezone.utc).isoformat()

    # Save latest report as test-report.json in project root
    with open(LATEST_REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    # Also keep per-build history in received_reports/
    build_num = str(payload.get("buildNumber", "manual"))
    status = str(payload.get("summary", {}).get("overallStatus", "UNKNOWN")).lower()
    history_file = os.path.join(HISTORY_DIR, f"report-build-{build_num}-{status}.json")
    with open(history_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    summary = payload.get("summary", {})
    print("\n============================================================")
    print("Test Report Received Successfully!")
    print(f"Job Name       : {payload.get('jobName', 'N/A')}")
    print(f"Build Number   : {build_num}")
    print(f"Agent Name     : {payload.get('agentName', 'N/A')}")
    print(f"Commit SHA     : {payload.get('commitSha', 'N/A')}")
    print(f"Overall Status : {summary.get('overallStatus', 'N/A')}")
    print(
        f"Tests          : {summary.get('passed', 0)} passed, "
        f"{summary.get('failed', 0)} failed, {summary.get('total', 0)} total"
    )
    print(f"Saved To       : {LATEST_REPORT_PATH}")
    print(f"History Copy   : {history_file}")
    print("============================================================\n")

    return jsonify(
        {
            "message": "Report received and saved successfully.",
            "savedFile": LATEST_REPORT_PATH,
            "historyFile": history_file,
            "overallStatus": summary.get("overallStatus", "UNKNOWN"),
        }
    ), 200


if __name__ == "__main__":
    print("============================================================")
    print("CSC418 Local Flask Report Receiver (FA23-BSE-039)")
    print("Listening on   : http://0.0.0.0:5001")
    print("Health Check   : http://127.0.0.1:5001/health")
    print("Report Endpoint: http://0.0.0.0:5001/report")
    print(f"Latest File    : {LATEST_REPORT_PATH}")
    print("============================================================")
    app.run(host="0.0.0.0", port=5001, debug=False)
    