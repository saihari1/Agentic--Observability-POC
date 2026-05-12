from datetime import datetime
import os


def generate_incident_report(analysis):

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    report = f"""
================ INCIDENT REPORT ================

Timestamp:
{timestamp}

Severity:
{analysis.get("severity")}

Issue:
{analysis.get("issue")}

Root Cause:
{analysis.get("root_cause")}

Impact:
{analysis.get("impact")}

Recommended Actions:
"""

    for action in analysis.get("recommended_actions", []):

        report += f"\n- {action}"

    report += "\n\n==============================================="

    filename = f"reports/incident_{timestamp}.txt"

    os.makedirs("reports", exist_ok=True)

    with open(filename, "w") as file:
        file.write(report)

    return report
