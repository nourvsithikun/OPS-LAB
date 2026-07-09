import base64
import random

SALT_TABLE = [0x13, 0x37, 0xC0, 0xDE, 0x7A, 0x11, 0x55]

def _rotate_char(ch, amount):
    return chr((ord(ch) + amount) % 255)

def ghost_mix(dummy_text):
    # Toy string transformation for display only.
    # It does not encrypt files and does not touch the filesystem.
    noise = []
    for idx, ch in enumerate(dummy_text):
        salt = SALT_TABLE[idx % len(SALT_TABLE)]
        noise.append(_rotate_char(ch, salt % 9))
    random.shuffle(noise)
    joined = "".join(noise)
    return base64.b64encode(joined.encode("latin1", errors="ignore")).decode("ascii")

def ghost_unmix_is_disabled():
    raise RuntimeError("Reverse operation disabled in demo mode")
