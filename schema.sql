create database if not exists soc_lite;
USE soc_lite;
create table if not exists logs (
id INT auto_increment PRIMARY KEY,
ip VARCHAR(45),
log_time DATETIME,
endpoint VARCHAR(255),
http_status INT);
create table alerts(
id INT auto_increment primary key,
ip VARCHAR(45),
alert_type VARCHAR(100),
severity VARCHAR(20),
detected_at DATETIME);

