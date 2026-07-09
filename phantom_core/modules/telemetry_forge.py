import json
from datetime import datetime

def forge_report(noise_map, mixed_string):
    hot = [k for k, v in noise_map.items() if v["entropy"] > 7.0]
    return {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "mode": "simulation",
        "risk_score": min(99, 40 + len(hot) * 9),
        "fake_hot_regions": len(hot),
        "cipher_preview": mixed_string[:32] + "...",
        "real_scan": False,
        "note": "Mock telemetry only"
    }

def dump_report(report, path="phantom_report.json"):
    # Writes a harmless local JSON report only.
    with open(path, "w", encoding="utf-8") as fp:
        json.dump(report, fp, indent=2)
    return path
