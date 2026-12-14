"""One line: the funniest excuse for being late.

Drafts written for this entry, then culled:
- an elevator collecting side quests on every floor
- a neighbour's wedding shoot casting me as chair-holder
- a smartwatch praising my sleep into an encore nap
- rehearsing this excuse in the shower, then an encore
- a crosswalk countdown winning a staring contest
- an umbrella opening indoors and its seven-year debt
- a parallel-parking lesson I dared not heckle
- face unlock demanding my ID-photo smile
- a fire drill I refused to treat as a suggestion

The revolving door survived: it is a picture anyone can see,
it needs no setup, and the doorman gives the loop a witness.
Saying it out loud sounds like a person, not a caption.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late — my building's revolving door wouldn't let me out, "
    "so I did three bonus laps and waved at the doorman twice."
)

LIMIT = 160
TARGET = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("the excuse came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; the cap is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    text.encode("utf-8")


def main():
    check(EXCUSE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open(TARGET, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise ValueError("what landed on disk is not the chosen line")
    check(written)
    print(f"{TARGET}: {len(written)} of {LIMIT} characters")
    print(written)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
