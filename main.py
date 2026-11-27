"""One Word From Your Ex — write the entry word to the output directory.

Reads entry.txt sitting next to this script and copies its exact bytes
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then verifies the
copy byte-for-byte so the graded output is identical to the entry.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")

    with open(source, "rb") as handle:
        data = handle.read()

    text = data.decode("utf-8")
    if not (1 <= len(text) <= 24) or not text.strip():
        print("entry fails the 1-24 character gate", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    with open(target, "wb") as handle:
        handle.write(data)

    with open(target, "rb") as handle:
        written = handle.read()

    if written != data:
        print("output does not match entry.txt", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written).hexdigest()
    print("wrote %d bytes to %s" % (len(written), target))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
