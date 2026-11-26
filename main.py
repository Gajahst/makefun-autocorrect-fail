"""Funniest Autocorrect Fail: writes one autocorrect fail line to /output/entry.txt."""
from pathlib import Path

ENTRY = "Thanks for the lovely service, Pastor Mike. My wife and I especially enjoyed the sinning. *SINGING. Oh God. Sorry."

# Gate: UTF-8 text of 1 to 199 characters, not only white space.
assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry fails the gate"

out = Path(__import__("os").environ.get("OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
