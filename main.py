"""The Solana One-Liner Open — entry.

One line pitching Solana in plain language: the network lets anyone,
anywhere, send and receive money in about a second for almost nothing —
no bank account, no waiting days for a transfer to clear. The line is
written to ``entry.txt`` under ``MAKEFUN_OUTPUT_DIR`` (default ``out``).
"""

import os

LINE = (
    "A street vendor in Jakarta can take payment from a customer in Berlin "
    "in about a second on Solana \u2014 no bank account, no three-day wait."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters long")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read-back self-check: the file on disk must be byte-for-byte the LINE.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt content does not match the entry line")


if __name__ == "__main__":
    main()
