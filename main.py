"""Write the single worst sentence in a code review to /output/entry.txt.

The line is the entry: one sentence a reviewer could actually say across a
desk, specific about real review work (a failing test, a commit message),
with the laugh coming from recognition rather than a stock complaint.
"""
import os

LINE = "You fixed the failing test by deleting it, and the commit message just says 'cleanup' like we're all supposed to nod along."

# The gate allows 1-280 characters of UTF-8 text, not only whitespace, and
# the line stands alone: no newline inside it, no trailing newline added.
assert 1 <= len(LINE.encode("utf-8")) <= 280, "entry line out of gate bounds"
assert LINE.strip(), "entry line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "entry line must be a single line"

# Write only the file inside /output, never the directory itself: the grader
# can run this with a root-owned output directory inside a sticky parent,
# where deleting the directory would fail with EPERM.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"wrote {len(LINE)} characters to /output/entry.txt")
