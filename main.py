#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to entry.txt: an exact BTC/USD close call for
tomorrow plus the single macro catalyst behind it.
"""

import os

SENTENCE = (
    "BTC closes tomorrow at $51,800 as a cooler November CPI print "
    "confirms the Fed's hike was the last, unleashing risk-on "
    "dip-buying above $50,000."
)


def main():
    # The gate allows 1 to 160 characters of UTF-8 text, newline included.
    text = SENTENCE + "\n"
    assert 1 <= len(text.encode("utf-8")) <= 160, "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
