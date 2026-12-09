"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes the chosen commit line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable), reads it back and
verifies it byte-for-byte, enforcing the competition gate: UTF-8 text,
1-100 characters, not whitespace-only.

Judge brief (sharpness first):
  1. A genuine one-line git commit subject for a Friday 5 PM production
     hotfix, clearly about that hotfix - not a slogan or headline.
  2. Sharpness: fewest hard words; a tired engineer glancing at the log
     at 5 PM on a Friday knows what broke and that it is fixed.
  3. Plausibility in a real shared history: sits in a repo log without
     embarrassment, follows commit-subject conventions.
  4. Wit drawn from the situation itself - the late hour, the panic, the
     broken deploy - not a pun bolted on.
  5. Restraint: no filler, no ticket noise, no explaining, no
     exclamation marks doing the work of precision.
"""

import os
import sys

# The line: the Friday deploy broke login; the fix is a revert.
# "Friday" carries the hour's humour (the cursed Friday deploy);
# "broke login" names the break in three words; "reverted" names the
# fix in one - the canonical Friday 5 PM move is undoing the bad deploy,
# not patching forward into the weekend.
LINE = "fix: Friday deploy broke login; reverted"

GATE_MIN = 1
GATE_MAX = 100


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return primary
    except OSError:
        return os.path.join("output", "entry.txt")


def main() -> int:
    # Gate on the line itself before writing anything.
    if not (GATE_MIN <= len(LINE) <= GATE_MAX):
        print(f"FAIL: line is {len(LINE)} chars, gate is 1-100", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("FAIL: line is whitespace-only", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)

    # Read back and verify byte-for-byte.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != LINE.encode("utf-8"):
        print("FAIL: written bytes do not match the line", file=sys.stderr)
        return 1
    if raw.decode("utf-8") != LINE:
        print("FAIL: round-trip decode mismatch", file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)} chars to {path}: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
