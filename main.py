"""One line for 2027: Bitcoin and AI agents, at most 200 characters."""

import os

# Revised: dated, sized and falsifiable (a regulated bank, $1m, no
# per-transaction approval), hedged by the honest twist that legal
# liability stays human. No price hype. 180 chars.
LINE = (
    "By 31 Dec 2027, a regulated bank will let an AI agent move at "
    "least $1 million in Bitcoin without per-transaction human "
    "approval — while a human stays legally liable for every sat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
