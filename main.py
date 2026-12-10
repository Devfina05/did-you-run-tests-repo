#!/usr/bin/env python3
"""The funniest 'Did You Run the Tests?' excuse.

Writes one line — the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not — to
/output/entry.txt.
"""

import os

ENTRY = "I ran the tests in my head \u2014 they passed, failed, appealed, and settled out of court before I could hit enter."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
