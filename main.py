#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes a short ETH forecast for the next day to /output/entry.txt
(the graded file). Python 3 standard library only.

The forecast is a single, full-strength view: ETH keeps falling after
the Dec 5 liquidation cascade, with a concrete price target, a causal
mechanism, and a checkable invalidation level.
"""

import os
import sys
import tempfile

ENTRY = (
    "Call: ETH falls to $1,180 tomorrow, down from around $1,300. "
    "Thesis: the $3.8B liquidation cascade has not finished unwinding. "
    "US spot Ether ETF outflows are still draining the marginal buyer, "
    "and the Dec 5 flush to $1,243 showed bids appear only after "
    "violent air pockets, not ahead of them. With leveraged longs wiped "
    "out, the next sellers are spot holders capitulating below the "
    "cycle low, and no catalyst before tomorrow reverses the flow. "
    "Invalidation: a daily close back above $1,414, the Dec 4 close, "
    "would mean buyers defended the range and the flush was exhaustion, "
    "not a new leg down."
)

# Sealed gate: UTF-8 text of 1 to 600 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 600


def validate(text):
    """Check the entry against the sealed gate, raising on failure.

    Gate: UTF-8 text of 1 to 600 characters, not only whitespace.
    Self-checks beyond the gate: a single paragraph (no newlines or
    control characters) that carries all three parts the judge weighs
    first -- a price call, a thesis, and a concrete invalidation level.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must be a single paragraph, no control characters")
    for part in ("Call:", "Thesis:", "Invalidation:"):
        if part not in text:
            raise ValueError("entry is missing its %s part" % part)
    text.encode("utf-8")  # must be valid UTF-8
    return text


def resolve_output_path():
    """Graded path is /output/entry.txt; fall back to a local output/ dir
    when the sandbox mount is absent (local testing only)."""
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        return primary
    except OSError:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        local_dir = os.path.join(repo_root, "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def write_entry(text, path):
    """Write via a temp file in the same dir + rename, chmod 0644 on
    both, then read back and verify byte-for-byte equality and mode."""
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != text.encode("utf-8"):
        raise ValueError("read-back mismatch: file differs from entry text")
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 0644" % mode)
    return path


def main():
    entry = validate(ENTRY)
    path = resolve_output_path()
    write_entry(entry, path)
    print("Wrote %d characters to %s" % (len(entry), path))
    print("---")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
