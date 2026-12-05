"""One-sentence restaurant review of the Moon.

Writes the entry text to /output/entry.txt (UTF-8, 1-240 chars).
Standard library only.
"""

import os

ENTRY = (
    "One star: the waiter answered 1.3 seconds late from Earth, "
    "the grey dust got into everything including the soup, and the "
    "only table with a view charges extra for the Earthrise \u2014 "
    "book it anyway, the view is the meal."
)


def validate_entry(text):
    """Check the entry text before writing it.

    Raises SystemExit on empty/whitespace-only text, text over the
    240-char gate, or text that cannot be encoded as UTF-8.
    Returns the validated text unchanged.
    """
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or whitespace only")
    if len(text) > 240:
        raise SystemExit("entry is %d chars, over the 240-char gate" % len(text))
    text.encode("utf-8")  # raises if not valid UTF-8 text
    return text


def verify_written(path, expected_text):
    """Read the written file back and compare it byte-for-byte.

    Raises SystemExit if the file is missing or its bytes differ
    from the expected UTF-8 encoding of the entry text.
    """
    with open(path, "rb") as fh:
        actual = fh.read()
    if actual != expected_text.encode("utf-8"):
        raise SystemExit("verification failed: %s does not match the entry text" % path)


def main():
    text = validate_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    verify_written(final_path, text)
    print("wrote %s (%d chars)" % (final_path, len(text)))


if __name__ == "__main__":
    main()
