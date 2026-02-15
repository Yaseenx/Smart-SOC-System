import mysql.connector
from mysql.connector import Error
from datetime import datetime
def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='bangalore12GE',
        database='soc_lite'
    )
def insert_log(ip, log_time, endpoint, http_status):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO logs (ip, log_time, endpoint, http_status)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (ip, log_time, endpoint, http_status))
    conn.commit()
    cursor.close()
    conn.close()
def insert_alert(ip, alert_type, severity):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
    INSERT INTO alerts (ip, alert_type, severity, detected_at)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(
        query,
        (ip, alert_type, severity, datetime.now())
    )
    conn.commit()
    cursor.close()
    conn.close()
