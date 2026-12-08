#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry: CAPTCHA.

Writes one invented memecoin name and its one-sentence pitch to
/output/entry.txt, exactly as the house gate scorer reads it.

The pitch: CAPTCHA is the only coin that asks you to prove you're human
before it takes your money. The name and the pitch need each other --
a captcha is the prove-you're-human test, and taking your money is what
every memecoin does -- the joke lands in one beat, the name is short
enough to repeat the next day, and the line reads like a real pitch
delivered with a completely straight face.

Deterministic: the same text on every run. Standard library only, no
network, no clock, no randomness, no files outside the repository and
the mounted output directory.
"""

from hashlib import sha256
from pathlib import Path

ENTRY = "CAPTCHA \u2014 the only coin that asks you to prove you're human before it takes your money."

# Pinned output, measured from the first local run (87 chars, 89 bytes):
# the program refuses to write anything but exactly this text.
EXPECTED_BYTES = 89
EXPECTED_SHA256 = "20766e4e6d72df5b05c13e9a112bd8105c699167f7749cafb3cdc3ade5531d04"


def main() -> None:
    # The house gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only white space. Refuse to write anything else.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate needs 1-160")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry bytes do not match the pinned sha256")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print(f"wrote {len(data)} bytes to {out}: {ENTRY}")


if __name__ == "__main__":
    main()
