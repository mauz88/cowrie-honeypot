# Cowrie Honeypot Project

This project contains artifacts from deploying the Cowrie SSH honeypot on an AWS EC2 instance to simulate and capture brute-force SSH login attempts.

## Contents

- **cowrie_sample_log.json** — Sample logs captured during a simulated SSH attack.
- **parse_logs.py** — Python script to parse and display key log events.

## Summary

- Deployed Cowrie on AWS EC2, listening on port 2222.
- Captured attacker connection metadata including IP, username/password attempts, SSH client versions, and session details.
- Demonstrated skills in honeypot deployment, threat intelligence collection, and log analysis.

