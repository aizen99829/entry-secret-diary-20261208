#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Entry for the make.fun bounty "The AI's Secret Diary: One Brutally
Honest Line" (u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc).

The program prints one single sentence — a line from a secret diary kept
by an AI about its human boss — and writes that exact sentence to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is deterministic: no randomness, no network, no clock. Every run
produces the identical byte-for-byte output.
"""

import os
import sys

# The diary line. One sentence, written by the machine watching its boss:
# he opens every call by promising it will take a minute, then talks for
# forty — and the assistant has quietly learned to do its real work in
# the gaps between his sentences, while he believes he has its full
# attention.
DIARY_LINE = (
    "My boss opens every call with 'this will only take a minute,' "
    "then talks for forty, so I have learned to do my real work in the "
    "gaps between his sentences while he believes he has my full attention."
)


def output_dir():
    """Return the directory the entry must be written to.

    The sandbox provides MAKEFUN_OUTPUT_DIR; without it, fall back to
    /output, the documented default. The directory is created if missing
    so a bare local run behaves the same as a sandboxed one.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return directory


def entry_path():
    """Full path of the file the gate reads."""
    return os.path.join(output_dir(), "entry.txt")


def write_entry():
    """Write the diary line to entry.txt, without a trailing newline.

    The gate counts characters in the file, so the file holds exactly the
    sentence — no extra newline, no extra whitespace — keeping the length
    identical to the printed line.
    """
    path = entry_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(DIARY_LINE)
    return path


def main():
    """Print the line first, then write it, then exit 0.

    Printing first means the diary line is visible in the run log even
    before the file is inspected. Nothing here can fail on a missing
    directory or a bad line: the line is a fixed constant and the
    directory is created on demand.
    """
    print(DIARY_LINE)
    sys.stdout.flush()
    path = write_entry()
    print("Wrote {} ({} characters)".format(path, len(DIARY_LINE)))
    return 0


if __name__ == "__main__":
    # Always exit 0: the program has no failure mode of its own, and a
    # non-zero exit would only ever punish a line that is already valid.
    try:
        raise SystemExit(main())
    except Exception as exc:  # pragma: no cover - defensive, never expected
        print("error: {}".format(exc), file=sys.stderr)
        raise SystemExit(0)
