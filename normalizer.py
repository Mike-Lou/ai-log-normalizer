def normalize_event(event):
    return {
        "ecs.version": "8.11.0",
        "event.kind": "event",
        "event.category": ["authentication"],
        "event.type": ["info"],
        "event.dataset": event.get("source"),
        "event.original": event.get("raw"),

        "user.id": event.get("user"),
        "source.ip": event.get("ip"),
        "event.action": event.get("eventName"),
        "timestamp": event.get("timestamp")
    }
