#!/usr/bin/env python3
"""Deadpan forecast for Puddleton, a city that does not exist.

Writes one deadpan weather line (128 characters, within the 160 limit)
to /output/entry.txt.
"""

import os

FORECAST = (
    "In Puddleton, rain falls only on the mayor's house; "
    "elsewhere 14 degrees and dry, and nobody in town "
    "finds this strange anymore."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"Wrote {len(FORECAST)} characters to {out_path}")


if __name__ == "__main__":
    main()
