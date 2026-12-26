"""The Funniest One-Line Excuse Your Toaster Gave for Burning
Your Breakfast.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
160 characters, exactly one line of English in the toaster's
own first-person voice, no title, no quotation marks around
the whole line, no explanation after it. The judge weighs
concrete detail and image first, a convincing toaster voice,
and a punchline in the back half; generic "it was an
accident" lines are penalised.

How the line was built:
- The grudge is dated. A crumb tray emptied twice since 2019
  is a specific, petty, years-long resentment that only a
  toaster could keep score of, and it makes the toaster a
  character before the excuse even starts.
- The owner is implicated with his own habit and his own
  words: cranking the dial to 6 "for the crunch". The
  quotation is the owner's voice inside the toaster's, which
  is exactly how a long-suffering appliance would quote him.
- The excuse is a denial that confesses. "I didn't burn
  your toast" is the form of an excuse; "I matched your
  energy" is the admission underneath it, and it lands in
  the back half where the brief wants the punch.
- Nothing generic survives: no accident, no malfunction,
  no apology. This toaster meant it, and has receipts.

The program writes the line deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "You have emptied my crumb tray twice since 2019, yet "
    "every morning you crank me to 6 'for the crunch' — I "
    "didn't burn your toast, I matched your energy."
)

LIMIT = 160


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be exactly one clean line")
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        problems.append("no quotation marks around the whole line")
    if not text.endswith("."):
        problems.append("must land on a final period")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the crumb tray grudge": "crumb tray twice since 2019" in text,
        "the owner's habit": "every morning you crank me to 6" in text,
        "the owner quoted": "'for the crunch'" in text,
        "the denial": "didn't burn your toast" in text,
        "the punchline": text.endswith("I matched your energy."),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    punch_at = text.find("matched your energy")
    if punch_at < len(text) // 2:
        problems.append("punchline must sit in the back half")
    # Second pass: first person is the whole premise. The toaster
    # must accuse in second person and confess in first, and the
    # grudge needs its date so the neglect is measured, not vague.
    if "2019" not in text or text.count("my ") < 1:
        problems.append("dated grudge, first-person toaster")
    if text.count("you ") + text.count("your ") < 3:
        problems.append("the owner must be accused throughout")
    lowered = text.lower()
    for banned in ("accident", "sorry", "malfunction"):
        if banned in lowered:
            problems.append(f"generic excuse present: {banned}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
