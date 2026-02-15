def classify_severity(alert_type):
    alert_type = alert_type.lower()
    if "brute" in alert_type:
        return "High"
    return "Low"
def enrich_alert(alert):
    return {
        "ip": alert["ip"],
        "alert_type": alert["alert_type"],
        "severity": classify_severity(alert["alert_type"])
    }
