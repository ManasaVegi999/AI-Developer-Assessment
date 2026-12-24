
def classify_issue(complaint):
    complaint = complaint.lower()

    if any(word in complaint for word in ["wire", "voltage", "circuit", "electrical", "power"]):
        issue = "Electrical"

    elif any(word in complaint for word in ["motor", "noise", "vibration", "gear", "bearing", "overheating"]):
        issue = "Mechanical"

    elif any(word in complaint for word in ["sensor", "temperature reading", "pressure reading", "signal"]):
        issue = "Sensor"

    else:
        issue = "Unknown"

    return issue

def assign_priority(complaint):
    complaint = complaint.lower()

    high_keywords = [
        "fire", "smoke", "sparking", "overheating",
        "machine stopped", "emergency", "leakage"
    ]

    medium_keywords = [
        "vibration", "unusual noise", "slow",
        "warning", "fluctuation"
    ]

    if any(word in complaint for word in high_keywords):
        return "High"

    elif any(word in complaint for word in medium_keywords):
        return "Medium"

    else:
        return "Low"

