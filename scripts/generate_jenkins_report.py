import json
import os
import re
import sys
from datetime import datetime, timezone

ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;]*m")

JEST_RESULTS_PATH = os.path.join("artifacts", "jest-results.json")
OUTPUT_REPORT_PATH = os.path.join("artifacts", "test-report.json")


def clean_text(text):
    return ANSI_ESCAPE.sub("", text).strip()


def main():
    if not os.path.exists(JEST_RESULTS_PATH):
        print(f"ERROR: Jest results file not found at {JEST_RESULTS_PATH}", file=sys.stderr)
        sys.exit(1)

    with open(JEST_RESULTS_PATH, "r", encoding="utf-8") as f:
        jest_data = json.load(f)

    tests = []
    for suite in jest_data.get("testResults", []):
        for assertion in suite.get("assertionResults", []):
            failures = assertion.get("failureMessages", [])
            failure_msg = clean_text("\n".join(failures)) if failures else None
            tests.append(
                {
                    "name": assertion.get("fullName") or assertion.get("title"),
                    "result": assertion.get("status", "unknown"),
                    "failureMessage": failure_msg,
                }
            )

    total = jest_data.get("numTotalTests", len(tests))
    passed = jest_data.get("numPassedTests", sum(1 for t in tests if t["result"] == "passed"))
    failed = jest_data.get("numFailedTests", sum(1 for t in tests if t["result"] != "passed"))
    overall_status = "PASSED" if (failed == 0 and total > 0) else "FAILED"

    report = {
        "studentName": "Muhammad Atif Kamran",
        "registrationNumber": "FA23-BSE-039",
        "course": "CSC418 - DevOps for Cloud Computing",
        "repository": os.environ.get("GIT_URL", "https://github.com/MuhammadAtifKamran/fa23-bse-039-jenkins-assignment.git"),
        "branch": os.environ.get("GIT_BRANCH", "main"),
        "commitSha": os.environ.get("GIT_COMMIT", "local"),
        "jobName": os.environ.get("JOB_NAME", "fa23-bse-039-assignment-pipeline"),
        "buildNumber": os.environ.get("BUILD_NUMBER", "0"),
        "agentName": os.environ.get("NODE_NAME", "fa23-bse-039-linux"),
        "executionTimestamp": datetime.now(timezone.utc).isoformat(),
        "tests": tests,
        "summary": {
            "total": total,
            "passed": passed,
            "failed": failed,
            "overallStatus": overall_status,
        },
    }

    os.makedirs("artifacts", exist_ok=True)
    with open(OUTPUT_REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"Generated JSON report at: {OUTPUT_REPORT_PATH}")
    print(f"Overall Status: {overall_status} ({passed} passed, {failed} failed, {total} total)")


if __name__ == "__main__":
    main()
    