from database import insert_log
from datetime import datetime
insert_log(
    ip = "127.0.0.1",
    log_time = datetime.now(),
    endpoint = "/health",
    http_status = 200
)
print("Log inserted successfully.")