"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production to /output/entry.txt.

Deterministic, offline, Python standard library only. The line is a
constant: every run produces byte-identical output.
"""

import os

# The line: an agent citing its own tests as proof the deploy is safe.
# Three beats — relief, twist, doom — in 46 characters.
LINE = "Tests are green. I wrote the tests. Deploying."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the competition gate before writing: 1-140 characters,
    # and not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("line fails the 1-140 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
