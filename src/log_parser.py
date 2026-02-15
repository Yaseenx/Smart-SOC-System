import re
from datetime import datetime
log_pattern = re.compile(r'(?P<ip>\d+\.\d+\.\d+\.\d+).*\[(?P<time>.*?)\].*"(?P<method>\w+) (?P<endpoint>.*?) HTTP.*" (?P<status>\d+)')
def parse_log_line(line):
    match = log_pattern.match(line)
    if not match:
        return None
    log_data = match.groupdict()
    log_time = datetime.strptime(log_data['time'], '%d/%b/%Y:%H:%M:%S')
    return {
        'ip': log_data['ip'],
        'log_time': log_time,
        'endpoint': log_data['endpoint'],
        'http_status': int(log_data['status'])
    }
