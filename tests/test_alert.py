from alerts import enrich_alert
raw_alerts = {
    "ip": "1.1.1.1",
    "alert_type": "Brute-force login attempts detected"
}
enriched = enrich_alert(raw_alerts)
print(enriched)
