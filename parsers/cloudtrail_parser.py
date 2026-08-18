import json

def parse_cloudtrail(path):
    with open(path, "r") as f:
        data = json.load(f)

    events = []
    for record in data.get("Records", []):
        events.append({
            "source": "cloudtrail",
            "eventName": record.get("eventName"),
            "user": record.get("userIdentity", {}).get("arn"),
            "ip": record.get("sourceIPAddress"),
            "timestamp": record.get("eventTime"),
            "raw": record
        })
    return events
