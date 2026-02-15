# Smart SOC System
# Developed by Yaseen Mohammed
from log_parser import parse_log_line
from detectors import detect_brute_force
from alerts import enrich_alert
from database import insert_log, insert_alert
LOG_FILE_PATH = "../data/sample_logs.txt"
def main():
    parsed_logs = []
    with open(LOG_FILE_PATH, "r") as file:
        for line in file:
            parsed = parse_log_line(line)
            if parsed:
                parsed_logs.append(parsed)
                insert_log(
                    parsed["ip"],
                    parsed["log_time"],
                    parsed["endpoint"],
                    parsed["http_status"]
                )
    raw_alerts = detect_brute_force(parsed_logs)
    for alert in raw_alerts:
        enriched = enrich_alert(alert)
        insert_alert(
            enriched["ip"],
            enriched["alert_type"],
            enriched["severity"]
        )
        print(
            f"[{enriched['severity']}] "
            f"{enriched['alert_type']} "
            f"from {enriched['ip']}"
        )
if __name__ == "__main__":
    main()



