"""One-Liner Laughs entry (u-coral-404-one-liner-laughs-aa872d41).

Writes one original one-line joke to /output/entry.txt.
Stdlib only (pathlib). No network, no file reads, no model calls.
Gate (RULES.txt): output must be UTF-8 text of 1-200 characters,
not whitespace only. The gate is validated here BEFORE any write.
"""

from pathlib import Path

JOKE = (
    "I finally organized my life into folders: 'miscellaneous', "
    "'miscellaneous 2', and one ominously named 'do not open'."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_joke(text):
    """Enforce the competition gate on a candidate joke string.

    Raises TypeError for a non-str, ValueError for any gate violation:
    empty, over 200 characters, whitespace only, or not a single line.
    """
    if not isinstance(text, str):
        raise TypeError("joke must be str, got %s" % type(text).__name__)
    if len(text) < 1:
        raise ValueError("gate: joke is empty (needs 1-200 characters)")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "gate: joke is %d characters, over the 200 limit" % len(text)
        )
    if not text.strip():
        raise ValueError("gate: joke is whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("gate: joke must be a single line (no newline)")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return text


def main():
    """Validate the joke against the gate, then write it exactly once."""
    joke = validate_joke(JOKE)  # gate check BEFORE any output is written
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: file bytes must be exactly the joke.
    OUTPUT_PATH.write_text(joke, encoding="utf-8")
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(joke)))


if __name__ == "__main__":
    main()
