#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — Make Fun entry program (Akun 2).

Writes one short price forecast for the close of 6 December 2026 to
/output/entry.txt. The call is built from the same live crash as the
sister entry but a different retracement: after the quantum panic flushed
$59,640 to $42,000 while $8.1 billion of leveraged longs washed out in a
day, a capitulation wick typically reclaims 38.2% first ($42,000 +
$6,738 = $48,738), so the entry calls $48,700, with $50,000 as the
rejection level that would void it. Gate: 1-280 characters; verified
output is 244 characters. Pure standard library.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December at $48,700. The quantum panic flushed "
    "$59,640 to $42,000 while $8.1 billion of leveraged longs washed out "
    "in a day. Capitulation wicks reclaim 38.2% first: $48,738. Wrong if "
    "$50,000 rejects again; then $44,100 follows."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
