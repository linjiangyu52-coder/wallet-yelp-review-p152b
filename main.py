"""One-line Yelp review, written by the wallet about its owner.

The wallet has been sat on through every purchase, so it reviews
the service it received: the impulse buy, the forgotten
subscription, and the pep talk it got once it was empty.
"""

LINE = (
    "★★☆☆☆ Sat on through a 2 a.m. $23 case for a phone he doesn't "
    "own and a gym app untouched since March; then he patted me, "
    "empty, and whispered 'we're saving now' — sir, I was the savings."
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Return the line unchanged if it fits the one-line rules."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    return line


def write_entry(line: str) -> str:
    """Write the entry where the grader reads it; return the path used."""
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(line)
    print(f"{len(line)} characters, written to {path}")


if __name__ == "__main__":
    main()
