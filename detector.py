
def detect_threat(event):
    alerts = []

    if event["failed_attempts"] >= 5:
        alerts.append("Multiple failed login attempts")

    if event["unknown_device"] == "Yes":
        alerts.append("Unknown device detected")

    if event["unusual_port"] == "Yes":
        alerts.append("Unusual network activity")

    return alerts