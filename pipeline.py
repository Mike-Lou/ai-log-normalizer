from parsers.cloudtrail_parser import parse_cloudtrail
from normalizer import normalize_event
import json

def run_pipeline():
    raw_events = parse_cloudtrail("sample_logs/cloudtrail.json")
    normalized = [normalize_event(e) for e in raw_events]

    with open("normalized_output.json", "w") as f:
        json.dump(normalized, f, indent=2)

    print("Normalization complete.")
