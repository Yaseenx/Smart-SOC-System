from log_parser import parse_log_line
line = '192.168.1.9 - - [21/Dec/2025:10:21:14] "POST /login HTTP/1.1" 401'
parsed = parse_log_line(line)
print(parsed)
