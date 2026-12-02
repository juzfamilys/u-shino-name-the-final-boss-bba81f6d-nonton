"""Name the Final Boss.

Writes the entry — one name for the final boss — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python standard library only. Deterministic: the same bytes on every run.
The joke is the bathos: the most terrifying thing at the end of the world is
not a demon but a middle manager, and his only weakness is a weekday.
"""

import os
import sys

ENTRY = (
    "Meet Gerald, the final boss: middle manager of the apocalypse, armed "
    "with a clipboard, a performance review, and absolutely no weaknesses "
    "except Tuesdays."
)


def validate(text):
    """Enforce the competition gate: 1-200 chars, one line, ends with a full stop."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError("entry must be <=200 characters, got %d" % len(text))
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    return text


def verify_output(path, expected):
    """Read the file back and prove the bytes on disk are exactly the entry."""
    with open(path, "rb") as handle:
        landed = handle.read()
    if landed != expected:
        raise ValueError("bytes on disk do not match the entry")
    validate(landed.decode("utf-8"))
    return landed


def main(argv):
    entry = validate(ENTRY)
    if "--check" in argv:
        print("check ok: %d characters, one line, ends with a full stop" % len(entry))
        print(entry)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    landed = verify_output(path, data)
    print("wrote %d bytes to %s" % (len(landed), path))
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
