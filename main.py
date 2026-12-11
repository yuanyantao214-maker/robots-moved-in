"""One-line entry for the make.fun bounty "The Robots Moved In: One-Line Joke Contest".

Writes a single joke line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

LINE = "The thermostat now charges me rent, the fridge judges my midnight snacks, and I — the cat — am the only one in this house who still works for treats."

MAX_CHARS = 240


def normalize_whitespace(text: str) -> str:
    """Collapse internal runs of whitespace to single spaces."""
    return " ".join(text.split())


def validate_line(line: str) -> str:
    """Strip and validate the entry line against the bounty limit."""
    text = normalize_whitespace(line)
    if not text:
        raise ValueError("entry line must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def entry_line() -> str:
    """Return the validated one-line entry."""
    return validate_line(LINE)


def write_entry(line: str, out_dir: str) -> str:
    """Write the line plus a trailing newline to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    line = entry_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(line, out_dir)
    print(f"Wrote entry to {path}")
    print(line)


if __name__ == "__main__":
    main()
