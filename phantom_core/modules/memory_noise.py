import random
import hashlib

def _chunk_name(i):
    raw = f"sector-{i}-phantom-{random.randint(1000, 9999)}"
    return hashlib.sha1(raw.encode()).hexdigest()[:10]

def build_noise_map(size=10):
    table = {}
    for i in range(size):
        addr = f"0x{random.randint(0x100000, 0xFFFFFF):X}"
        table[addr] = {
            "chunk": _chunk_name(i),
            "entropy": round(random.uniform(4.1, 7.9), 3),
            "flag": random.choice(["RX", "RW", "NOOP", "GHOST"]),
            "real_memory": False
        }
    return table

def pretty_noise(table):
    for addr, meta in table.items():
        print(f"{addr} -> {meta['chunk']} entropy={meta['entropy']} flag={meta['flag']}")
