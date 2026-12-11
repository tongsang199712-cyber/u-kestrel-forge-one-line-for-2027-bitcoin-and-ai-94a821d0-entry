"""One line for 2027: Bitcoin and AI, at most 200 characters.

A prediction worth making is dated, sized and falsifiable, so this
one names a deadline, a regulated bank and a million dollars. The
twist is the part nobody puts in the pitch deck: the agent moves
the coins, but a human still carries the legal liability.
"""

import os

LINE = (
    "By 31 Dec 2027, a regulated bank will let an AI agent move at "
    "least $1 million in Bitcoin without per-transaction human "
    "approval — while a human stays legally liable for every sat."
)


def write_entry() -> None:
    assert 1 <= len(LINE) <= 200, "the prediction must fit one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    write_entry()
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
