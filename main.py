"""Funniest Autocorrect Fail: a make.fun entry.

Writes one autocorrect fail to /output/entry.txt.
"""
import os

ENTRY = (
    "So sorry for your loss. Your mom was a wonderful woman and an incredible crook. "
    "*COOK. An incredible COOK. I'm so sorry."
)

# Gate: UTF-8 text of 1 to 199 characters, not only white space.
assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry fails the gate"

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
