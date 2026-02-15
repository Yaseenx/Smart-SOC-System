from collections import defaultdict
failed_counts = 5
def detect_brute_force(log_entries):
    failed_logins = defaultdict(int)
    alerts = []     
    for log in log_entries:
        if log["http_status"] == 401:
            failed_logins[log["ip"]] += 1
            if failed_logins[log["ip"]] == failed_counts:
                alerts.append({
                    "ip": log["ip"],
                    "alert_type": "Brute Force Login Attempt"
                })
    return alerts
  
        