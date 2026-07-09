import random
import string
from pathlib import Path

def token(n=16):
    return "".join(random.choice(string.ascii_uppercase + string.digits) for _ in range(n))

def main():
    out = Path("samples/generated_noise.txt")
    out.parent.mkdir(exist_ok=True)
    lines = []
    for _ in range(30):
        lines.append(f"PHANTOM_{token(8)}::{token(12)}::NOOP")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote harmless fake noise to {out}")

if __name__ == "__main__":
    main()
