import time
import random

_FAKE_ENDPOINTS = [
    "blackhole.local",
    "null-route.invalid",
    "example.invalid",
    "lab-control.offline"
]

def _fake_packet(n):
    return {
        "seq": n,
        "dst": random.choice(_FAKE_ENDPOINTS),
        "sleep": random.choice([3, 5, 8, 13]),
        "status": random.choice(["ghosted", "queued", "ignored", "mirrored"]),
        "bytes": random.randint(12, 98)
    }

def fake_beacon_loop(rounds=5):
    # No socket, no requests, no external connection.
    # It only prints fake beacon-looking messages.
    for x in range(rounds):
        pkt = _fake_packet(x + 1)
        time.sleep(0.05)
        print(
            f"[beacon:shadow] seq={pkt['seq']} dst={pkt['dst']} "
            f"sleep={pkt['sleep']}s bytes={pkt['bytes']} status={pkt['status']}"
        )
    print("[beacon:shadow] offline simulation terminated")
