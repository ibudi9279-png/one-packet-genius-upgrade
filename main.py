"""One Packet, One Genius Upgrade entry.

Candidate selection: the field is saturated with chili crisp and yolk-plus-mayo
tonkotsu lines, so I drafted about ten upgrades (chili crisp, Kewpie yolk,
shrimp paste, kecap manis, cheese slice, lacy fried egg, tahini, kimchi butter,
milk broth, scallion oil) and kept the best version of the familiar premise
instead of discarding it: tempering one yolk with exactly three spoonfuls of
hot broth until it ribbons. That single exact mechanism, tossed off the heat,
turns watery soup glossy, golden and lip-coating, and the closing money
consequence ("an $18 ramen-shop bowl for coins") gives the deliciousness a
price tag a chef judge can feel. The sentence uses 179 of the 180 characters
the gate allows.
"""

import os
import sys

ENTRY = (
    "Temper one yolk with three spoonfuls of hot broth until it ribbons, "
    "toss off the heat, and watery soup turns glossy, golden and "
    "lip-coating, like an $18 ramen-shop bowl for coins."
)


def check(text):
    """Gate guard: one non-blank line of 1 to 180 characters, one sentence."""
    if not text.strip():
        return "blank entry"
    if text != text.strip():
        return "entry must not start or end with white space"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not 1 <= len(text) <= 180:
        return "entry must be 1 to 180 characters, got %d" % len(text)
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence ending in a full stop"
    return None


def main():
    problem = check(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
