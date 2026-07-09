import time
import random

_STAGE = [
    "resolving phantom import graph",
    "checking dummy sandbox label",
    "loading fake opcode aliases",
    "warming simulation cache",
    "binding mock telemetry pipes",
    "arming harmless console output"
]

def _jitter():
    return round(random.uniform(0.02, 0.09), 3)

def boot_sequence():
    print("[boot] Phantom loader entering lab mode")
    for i, stage in enumerate(_STAGE, start=1):
        time.sleep(_jitter())
        marker = hex((i * 1337) ^ 0xC0FFEE)
        print(f"[loader:{i:02}] {stage} :: marker={marker}")
    print("[boot] lab mode active: no real loader behavior enabled")
