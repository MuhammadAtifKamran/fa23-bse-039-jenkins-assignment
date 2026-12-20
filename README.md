# CSC418 Assignment 3 — Jenkins Pipeline Automation & Controller-Agent Architecture

**Student Name:** Muhammad Atif Kamran  
**Registration Number:** FA23-BSE-039  
**Course:** CSC418 — DevOps for Cloud Computing  
**Instructor:** Sir Muhammad Kamran  
**Campus:** COMSATS University Islamabad, Attock Campus

---

## Project Overview

This project reuses the Midterm **Assignment Submission Portal** (Node.js, HTML/CSS/JavaScript, and Jest automated tests) and implements a complete Continuous Integration (CI) workflow using **Jenkins in a Dockerized Controller-Agent architecture** along with an external **Flask local report receiver**.

### Features Tested Automatically
1. **Valid Submission:** Complete student details and valid HTTP/HTTPS submission URL are saved and displayed.
2. **Missing Registration Number:** Rejected with a validation error message.
3. **Invalid Submission URL:** Rejected and not saved.

---

## Project Structure

- `server.js`, `public/` — Assignment Submission Portal application.
- `tests/submission.test.js` — Automated Jest test suite (3 required test cases).
- `receiver/flask_receiver.py` — External Flask report receiver listening on `0.0.0.0:5001/report`.
- `scripts/generate_jenkins_report.py` — Parses actual Jest results into `artifacts/test-report.json`.
- `scripts/send_jenkins_report.py` — Sends the JSON report to `http://host.docker.internal:5001/report`.
- `Jenkinsfile` — 7-stage Declarative Jenkins Pipeline executing on agent `fa23-bse-039-linux`.
- `requirements.txt` — Python dependencies (`flask`, `requests`).

---

## Unique Naming Convention (`fa23-bse-039`)

| Component | Name |
| --- | --- |
| Jenkins Controller Container | `fa23-bse-039-jenkins-controller` |
| Jenkins Agent Container | `fa23-bse-039-jenkins-agent` |
| Jenkins Agent Node Name | `fa23-bse-039-linux` |
| Jenkins Agent Label | `fa23-bse-039-linux` |
| Jenkins Pipeline Job | `fa23-bse-039-assignment-pipeline` |
| Controller Volume | `fa23-bse-039-jenkins-home` |
| Agent Workspace Volume | `fa23-bse-039-agent-workspace` |
| Docker Network | `fa23-bse-039-jenkins-network` |

---

## Setup & Execution Instructions

### 1. Clone the Repository
```bash
git clone [https://github.com/MuhammadAtifKamran/fa23-bse-039-jenkins-assignment.git](https://github.com/MuhammadAtifKamran/fa23-bse-039-jenkins-assignment.git)
cd fa23-bse-039-jenkins-assignment

