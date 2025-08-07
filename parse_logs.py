import json

def parse_log_file(filename):
    with open(filename, 'r') as f:
        logs = json.load(f)

    for event in logs:
        event_type = event.get("eventid", "unknown")
        timestamp = event.get("timestamp", "no timestamp")
        src_ip = event.get("src_ip", "no src ip")
        message = event.get("message", "")

        print(f"[{timestamp}] {event_type} from {src_ip} — {message}")

if __name__ == "__main__":
    parse_log_file("cowrie_sample_log.json")

