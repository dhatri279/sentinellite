# SentinelLite

Security Log & Network Threat Analyzer built with Python, Flask, HTML/CSS and SQLite.

## Problem
Small teams get flooded with raw security logs and cannot spot attacks early
without expensive tools.

## MVP (building now)
- Upload security log CSV
- Parse timestamp, source IP, username, event type, destination port, status
- Detect brute force: 5+ failed logins from one IP in 10 minutes
- Detect port scan: one IP touches 10+ distinct ports in 5 minutes
- Detect user targeting: 5+ failed logins for one username in 10 minutes
- Dashboard with alerts, severity, top source IPs, search/filter
- Export alerts as CSV

## Out of scope for v1
Live packet capture, real-time streaming, machine learning, user accounts.

## Sample log format
timestamp,source_ip,username,event_type,dest_port,status

## Status
In development. First milestone: CSV parser + SQLite storage.
