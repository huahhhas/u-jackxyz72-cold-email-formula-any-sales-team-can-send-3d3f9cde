#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send — writes the entry text."""
import os
from pathlib import Path

ENTRY = 'SUBJECT — pick one:\n1. {{FirstName}}, {{trigger}} at {{Company}}?\n2. {{Pain}} costing {{Company}} {{metric}}?\n3. Quick idea for {{Team}}\'s {{workflow}}\n4. How {{PeerCompany}} cut {{pain}} {{result}}\n\nFILL IN 20 SEC: trigger = hire/launch/post you saw · pain = costly problem · proof = real customer + number (delete if none).\n\nHi {{FirstName}} — saw {{Company}} {{trigger: e.g. just hired 12 reps}}. Teams then usually hit {{pain}} before {{next milestone}}.\n\nWe help {{Team}} {{outcome}} without {{usual cost/hassle}}: {{Product}} {{how it works, plainly}}. {{Proof: PeerCompany got result in timeframe.}}\n\nWorth a look? Reply "send" and I\'ll share a 2-minute teardown of {{their workflow}} — 3 fixes you can use either way, no call required. If {{pain}} isn\'t a priority, reply "close" and I\'ll stop.\n\n— {{Name}}, {{Title}}\n\nFOLLOW-UP (Day 3) — Subject: close the loop?\n{{FirstName}}, floating this up. Send the {{workflow}} teardown, or close the file? One word: "send" or "close".'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
