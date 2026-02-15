from detectors import detect_brute_force
fake_logs = [
    {"ip": "1.1.1.1", "http_status": 401},
    {"ip": "1.1.1.1", "http_status": 401},
    {"ip": "1.1.1.1", "http_status": 401},
    {"ip": "1.1.1.1", "http_status": 401},
    {"ip": "1.1.1.1", "http_status": 401},
]
alerts = detect_brute_force(fake_logs)
print(alerts)
