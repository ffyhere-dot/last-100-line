"""Write the one-line entry for 'What You'd Do With Your Last $100'."""

import os

LINE = (
    "$58 to keep my phone on for job callbacks, $27 for rice, eggs and bus "
    "fare, $15 for a haircut before Monday's 9 a.m. interview — not to feel "
    "hopeful, just to stay reachable, fed and employable for one more week."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue
        os.chmod(path, 0o644)
        return
    raise OSError("could not write entry.txt to /output or the working directory")


if __name__ == "__main__":
    main()
