"""Your Cat's Name and Why It's Called That: One Line — entry program (Akun 2).

Writes one line of plain text — the cat's name and the real reason
behind it — to /output/entry.txt. Stdlib only; direct write + chmod 0644.
"""

import os

ENTRY = "Router. He sits on the Wi-Fi box every night at 9 PM. The internet dies. He purrs. I named the problem, not the cat."

MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_entry(text):
    """Gate: one non-blank single line, 1-280 characters, valid UTF-8.

    Raises SystemExit with a clear message on any failure so a bad
    entry can never be written silently.
    """
    if not isinstance(text, str):
        raise SystemExit("entry must be a str, got %s" % type(text).__name__)
    if not text or text.isspace():
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise SystemExit(
            "entry must be %d-%d chars, got %d" % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit("entry must be valid UTF-8: %s" % exc)
    return text


def build_output(text):
    """Return the exact validated entry text to write (no trailing newline)."""
    return validate_entry(text)


def resolve_output_dir():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


class EntryWriter:
    """Writes the validated entry to entry.txt with mode 0644."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    @property
    def path(self):
        return os.path.join(self.out_dir, "entry.txt")

    def write(self, text):
        content = build_output(text)
        os.makedirs(self.out_dir, exist_ok=True)
        with open(self.path, "w", encoding="utf-8", newline="") as f:
            f.write(content)
        os.chmod(self.path, 0o644)
        return self.path, len(content)


def main():
    writer = EntryWriter(resolve_output_dir())
    path, size = writer.write(ENTRY)
    print("wrote %s (%d chars)" % (path, size))


if __name__ == "__main__":
    main()
