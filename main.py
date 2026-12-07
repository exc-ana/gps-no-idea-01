#!/usr/bin/env python3
"""Entry for make.fun bounty "The GPS Has No Idea Where You Are".

Writes exactly one joke line -- a GPS unit speaking to a driver who is
completely lost -- to <output dir>/entry.txt, where the output dir is
$MAKEFUN_OUTPUT_DIR in the grader sandbox (stand-in for /output) and
defaults to /output when the variable is unset.

Stdlib only. Fully deterministic: the same constant line every run.
Before writing, the line passes a self-check (exactly one line,
1-200 UTF-8 characters, not whitespace-only); if the gate fails the
program exits with a clear error and writes nothing.
Never deletes or recreates the output directory itself; only writes a
file inside it. The file is chmod 0644 so the grader (running as an
unprivileged user) can read it.
"""

import os

JOKE = (
    "You have reached your destination. It is a cornfield. "
    "I am as surprised as you are, and I brought us here."
)


def validate_joke(line: str) -> None:
    """Self-check: the joke line must satisfy the bounty gate before
    anything is written -- exactly one line, 1-200 UTF-8 characters,
    and not whitespace-only. Fails loudly instead of writing bad output."""
    if "\n" in line or "\r" in line:
        raise ValueError("self-check failed: joke must be exactly one line")
    if not line.strip():
        raise ValueError("self-check failed: joke must not be whitespace-only")
    n = len(line.encode("utf-8"))
    if not 1 <= n <= 200:
        raise ValueError(
            f"self-check failed: joke is {n} UTF-8 characters, must be 1-200"
        )


def main() -> None:
    validate_joke(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
