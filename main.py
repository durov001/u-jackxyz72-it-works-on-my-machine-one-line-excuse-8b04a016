"""Three Minutes Behind the Server — make.fun entry for It Works on My Machine.

Writes one line (162 characters) to /output/entry.txt:
the excuse is a slow clock, not a stale env var — the bug simply
hasn't happened yet on the one machine behind the server.
"""

import os

LINE = "It works on my machine — mine runs three minutes behind the server, so the bug hasn't happened yet. Production is on time, and the CTO watched it arrive at 09:03."

# Gate: the entry must be 1..200 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
