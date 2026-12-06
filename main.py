"""Your Cat's Name and Why It's Called That: One Line — entry program (Akun 2).

Writes one line of plain text — the cat's name and the real reason
behind it — to /output/entry.txt. Stdlib only; direct write + chmod 0644.
"""

import os

ENTRY = "Router. He sits on the Wi-Fi box every night at 9 PM. The internet dies. He purrs. I named the problem, not the cat."


def validate(text):
    """Gate: one non-blank line, 1-280 characters."""
    assert text and not text.isspace(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars, got %d" % len(text)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    validate(ENTRY)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
