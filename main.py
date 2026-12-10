#!/usr/bin/env python3
"""The funniest 'Did You Run the Tests?' excuse.

Writes one line — the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not — to
/output/entry.txt.
"""

import os
import sys

ENTRY = "I ran the tests in my head \u2014 they passed, failed, appealed, and settled out of court before I could hit enter."


def verify() -> int:
    """Validate the entry without writing anything; print a report."""
    checks = []
    try:
        text = ENTRY.encode("utf-8").decode("utf-8")
        checks.append(("utf-8", True, "entry is valid UTF-8"))
    except UnicodeError:
        checks.append(("utf-8", False, "entry is not valid UTF-8"))
        text = ""
    checks.append(("non-whitespace", bool(text.strip()), "entry is non-empty and not only whitespace"))
    checks.append(("single-line", "\n" not in text and "\r" not in text, "entry is a single line"))
    checks.append(("length", 1 <= len(text) <= 140, f"entry length is {len(text)} chars (gate 1-140)"))
    print("Verification report for /output/entry.txt")
    ok = True
    for name, passed, detail in checks:
        print(f"  [{'PASS' if passed else 'FAIL'}] {name}: {detail}")
        ok = ok and passed
    print("VERIFIED: entry is valid" if ok else "VERIFICATION FAILED")
    return 0 if ok else 1


def main() -> None:
    if "--verify" in sys.argv[1:]:
        raise SystemExit(verify())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
