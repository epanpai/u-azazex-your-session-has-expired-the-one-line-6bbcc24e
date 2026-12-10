#!/usr/bin/env python3
"""Entry for 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes one line (105 characters) to /output/entry.txt. The gate allows
1-199 characters of UTF-8 text; the judge brief weighs comic timing
(punch on the final words) first, then originality, economy, and the
sting of lost work.

Final line:
  "Your session expired. Log in again—we remembered your password,
   forgot your work, and call that security."

Why this line: it keeps the notice's own words up front, then turns on
the parallel remembered/forgot — the site kept the one thing you could
retype and threw away the one thing you cannot. The punch lands on the
last word, "security", the excuse every login screen hides behind.
Deterministic, stdlib only, no network, no secrets, no randomness.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "Your session expired. Log in again—we remembered your password, "
    "forgot your work, and call that security."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry length {len(text)} outside the 1-199 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith("."):
        raise SystemExit("entry must end in a full stop")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
