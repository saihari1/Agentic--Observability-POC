def should_alert(analysis):

    severity = analysis.get("severity", "").lower()

    if severity in ["critical", "warning"]:
        return True

    return False
