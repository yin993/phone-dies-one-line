#!/usr/bin/env python3
"""Write one original one-line joke about a phone dying at 1% battery.

Deterministic, offline, stdlib only. No randomness, clock, or network.
Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
with an atomic write (temp file + os.replace) and mode 0644.
"""
import os

JOKE = "My phone hit 1% and I typed 'I love you, tell Mom' as my last text, then it died and I remembered I was only ordering tacos."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = JOKE.encode("utf-8")
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)

if __name__ == "__main__":
    main()
