#!/usr/bin/env python3
"""The AI shorts formula: hook, caption, retention.

Hook in one second by showing the impossible first, caption it like a
secret, and hold retention with one surprise every three seconds —
never explain the trick, end mid-sentence so they watch it twice. The
formula is impossible plus secret plus surprise equals loop. The gate
is a (minimum, maximum) pair unpacked at the top; the file is opened
in text mode with newline="" so no platform newline translation can
sneak a trailing newline into the entry. Stdlib only.
"""

import os

MIN_CHARS, MAX_CHARS = (1, 280)
FORMULA_TEXT = "Hook in 1 second: show the impossible first. Caption it like a secret. Retention: one surprise every 3 seconds, never explain the trick, end mid-sentence so they watch it twice. Formula: impossible + secret + surprise = loop."
OUTFILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    text = FORMULA_TEXT.strip()
    count = len(text)
    if "\n" in text or "\r" in text:
        raise SystemExit("formula must be a single line, no line breaks")
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit("formula is %d chars, gate is %d-%d" % (count, MIN_CHARS, MAX_CHARS))
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)
    with open(OUTFILE, "w", encoding="utf-8", newline="") as stream:
        stream.write(text)
    print("shorts formula: %d characters written to %s" % (count, OUTFILE))


if __name__ == "__main__":
    main()
