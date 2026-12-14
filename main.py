"""One-line entry: the funniest excuse for being late.

Writes exactly one line to /output/entry.txt (UTF-8). When /output is not
writable (local test runs), falls back to ./output/entry.txt so the same
script can be verified outside the grader sandbox.
"""

import os

ENTRY = (
    "Sorry I'm late; two pigeons were in a custody battle over half a "
    "croissant, and I was legally required to hear the verdict."
)


def write_entry() -> str:
    """Write the one-line entry and return the path that was written."""
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError as error:  # /output missing or read-only locally
            last_error = error
    raise last_error


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(ENTRY)} chars to {written}")
