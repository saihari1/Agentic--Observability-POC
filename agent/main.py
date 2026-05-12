from collector import stream_logs
from analyzer import analyze_log
from decision_engine import should_alert
from incident_reporter import generate_incident_report
from mailer import send_email

import hashlib
import time


ALERT_CACHE = {}

ALERT_COOLDOWN_SECONDS = 300


def generate_incident_key(analysis):

    unique_string = (
        f"{analysis.get('severity')}-"
        f"{analysis.get('issue')}-"
        f"{analysis.get('root_cause')}"
    )

    return hashlib.md5(unique_string.encode()).hexdigest()


def is_duplicate_alert(incident_key):

    current_time = time.time()

    if incident_key in ALERT_CACHE:

        last_alert_time = ALERT_CACHE[incident_key]

        if current_time - last_alert_time < ALERT_COOLDOWN_SECONDS:
            return True

    ALERT_CACHE[incident_key] = current_time

    return False


def main():

    print("\nAI Incident Response Agent Started...\n")

    for log in stream_logs():

        print("\n================================================")
        print("NEW TELEMETRY EVENT")
        print("================================================\n")

        print(log)

        analysis = analyze_log(log)

        print("\n================================================")
        print("AI ANALYSIS")
        print("================================================\n")

        print(analysis)

        if not should_alert(analysis):
            continue

        report = generate_incident_report(analysis)

        print("\n================================================")
        print("INCIDENT REPORT")
        print("================================================\n")

        print(report)

        incident_key = generate_incident_key(analysis)

        if is_duplicate_alert(incident_key):

            print("\nDUPLICATE ALERT DETECTED — EMAIL SUPPRESSED\n")

            continue

        send_email(
            subject=f"[{analysis.get('severity').upper()}] Incident Detected",
            body=report,
        )

        print("\nEMAIL ALERT SENT\n")


if __name__ == "__main__":
    main()
