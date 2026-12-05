"""Indonesia in One Line — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: 181 chars, 184 bytes incl. trailing newline,
# 34 words, 1 line. Gate 1-280 chars; target band 150-230 B.

import os

ENTRY = "At 5 a.m. in Ubud the roosters start before the call to prayer, and the warung owner slides you nasi goreng for 15,000 rupiah saying 'eat, the volcano is waiting' — book the flight."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
