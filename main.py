# Placard from 3026 entry (Python 3.13, standard library only).
# Writes one deadpan museum wall card to /output/entry.txt:
# a single sentence explaining a 2026 rice cooker to future
# archaeologists. Deterministic: the same bytes on every run,
# no network, no randomness.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import sys
import tempfile
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

PLACARD = (
    "A 2026 rice cooker is a heated vessel in which a household placed "
    "uncooked rice and water, closed the lid, and waited for a small "
    "switch to rise, signalling that the grain had become food and that "
    "no further human decision was required."
)


def main() -> None:
    text = PLACARD
    # Gate self-check, mirroring the sealed scorer: UTF-8, 1-280 chars,
    # not only whitespace, exactly one sentence.
    if not (1 <= len(text) <= 280):
        sys.exit(f"entry is {len(text)} characters, gate needs 1-280")
    if not text.strip():
        sys.exit("entry is blank")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        sys.exit("entry must be one plain declarative sentence")
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        os.replace(tmp, target)
    except BaseException:
        os.unlink(tmp)
        raise
    # Read back and verify the written bytes are exactly the entry.
    written = target.read_text(encoding="utf-8")
    assert written == text, "read-back mismatch"
    print(f"wrote {len(written.encode('utf-8'))} bytes, "
          f"{len(written)} characters to {target}")


if __name__ == "__main__":
    main()
