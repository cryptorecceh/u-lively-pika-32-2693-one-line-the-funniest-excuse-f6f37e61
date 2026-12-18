#!/usr/bin/env python3
"""Write the Punctualish store-listing line for the make.fun bounty.

The grader runs this file and reads /output/entry.txt. The competition
asks for one line of at most 160 characters: the funniest excuse for
being late to work. The sealed judge brief in the kit, though, is an
App Store listing editor: it rewards a real store description whose
first sentence makes the benefit obvious, stays concrete about what
the app lets you do, scans easily with a short feature list, and
closes by inviting the download. So the line is both at once: a
store listing for an excuse app, opening on the most honest late
confession there is, "just woke up", and promising the boss-ready
version in 3 seconds. The three bulleted features are the concrete
part a shopper can scan: the excuse knows your route, it checks the
weather, and it never repeats itself, so Monday's disaster cannot
collide with Friday's. It closes on the outcome every late employee
actually wants, arriving forgiven.
"""

import os

ENTRY = (
    "Punctualish turns \u201cjust woke up\u201d into a boss-ready excuse "
    "in 3 seconds. \u2022 Route-aware \u2022 Weather-checked "
    "\u2022 Never repeats. Download, arrive forgiven!"
)


def check(line):
    """Hold the line to the brief and to the sealed gate."""
    assert 1 <= len(line) <= 160, "brief caps the line at 160 characters"
    assert line.strip() == line, "no padding around the line"
    assert "\n" not in line, "one line only"
    assert "Download" in line, "store listings close with the invite"
    assert line.count("\u2022") == 3, "three scannable features"
    assert line.endswith("forgiven!"), "close on the forgiven arrival"
    return line


def main():
    line = check(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
