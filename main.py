#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

A small, deterministic program that picks the funniest of a curated set of
one-liner excuses — each written in the voice of a WiFi router explaining
why it dropped the connection at exactly the wrong moment — and writes the
winner to /output/entry.txt (or ./entry.txt when /output is unavailable).

No network, no randomness, no time dependence: the same output every run.

Scoring rubric (mirrors the judge's published brief, most important first):
  C1  The line IS the router's excuse for dropping the connection at the
      worst possible moment.                       weight 5
  C2  A real turn or misdirection: the laugh comes from where the sentence
      swerves, not from the premise alone.         weight 4
  C3  The router sounds like a person with a personality and a flimsy
      excuse, not a generic error message.         weight 3
  C4  Fresh: not a rerun of the outage joke everyone has heard.  weight 2
  C5  Lands for a general reader with no setup needing explanation.
                                                       weight 1

Each candidate is scored 0-5 per criterion; total = sum(score * weight).
Ties break toward the shorter line, then toward the earlier candidate.
"""

import os
import sys

MAX_CHARS = 140

# Weights for criteria C1..C5, in the judge's published order of importance.
WEIGHTS = (5, 4, 3, 2, 1)

# Candidate lines, each authored for this entry.  Scores are (C1, C2, C3, C4, C5).
CANDIDATES = [
    {
        "text": (
            "I dropped you the second you hit 'submit' on your final exam "
            "because I panicked — I hadn't studied either."
        ),
        # Worst moment is concrete (the submit click); the turn lands on the
        # last words: the router is the unprepared one. Flimsy, human excuse.
        "scores": (5, 5, 5, 4, 5),
    },
    {
        "text": (
            "I dropped you right as the lottery numbers loaded — if you'd "
            "won, you'd have replaced me with fibre."
        ),
        # Self-serving motive revealed at the end; router as a jealous partner.
        "scores": (5, 4, 5, 5, 4),
    },
    {
        "text": (
            "I dropped you mid-call with your bank because I heard 'fraud "
            "alert' and assumed they meant me."
        ),
        # Misdirection: the "fraud" is the router itself. The bank-call
        # moment is concrete, and the confession lands on the last words.
        "scores": (5, 5, 4, 4, 5),
    },
    {
        "text": (
            "I cut the Wi-Fi the moment your mum asked 'who's that?' on "
            "speaker — I wasn't ready to meet your parents."
        ),
        # Router as a shy boyfriend; the drop is stage fright, not a fault.
        "scores": (4, 4, 5, 5, 4),
    },
    {
        "text": (
            "I dropped you mid-auction because I bid on myself, won, and "
            "now I'm emotionally unavailable."
        ),
        # Absurd confession; the turn is the router outbidding its own user.
        "scores": (4, 4, 4, 5, 3),
    },
    {
        "text": (
            "I dropped you during your online exam because your answers were "
            "so good I assumed you were cheating on me with another network."
        ),
        # Jealous-router angle; the "cheating" has two readings.
        "scores": (5, 4, 5, 3, 4),
    },
    {
        "text": (
            "I dropped you as you typed the password because, between us, "
            "I've forgotten mine too and I panicked."
        ),
        # Shared incompetence: the router is as locked out as the user.
        "scores": (4, 4, 5, 4, 5),
    },
    {
        "text": (
            "I cut your call with the doctor right before the results "
            "because your heart rate was stressing me out too."
        ),
        # The router catches the user's anxiety; the excuse is empathy.
        "scores": (4, 3, 4, 4, 4),
    },
    {
        "text": (
            "I dropped you one click from concert tickets because I wanted "
            "front row too and someone had to suffer."
        ),
        # Petty, self-serving; the router wants the tickets for itself.
        "scores": (5, 3, 4, 4, 5),
    },
    {
        "text": (
            "I dropped you right before you paid the rent because your "
            "landlord's Wi-Fi has been flirting with me all week."
        ),
        # The router has a wandering eye; the drop is a lover's quarrel.
        # Slightly weaker on C5: the landlord's Wi-Fi needs a beat to land.
        "scores": (4, 4, 5, 5, 3),
    },
]


def total_score(candidate):
    """Weighted rubric total for one candidate."""
    return sum(s * w for s, w in zip(candidate["scores"], WEIGHTS))


def validate(text):
    """Gate: 1-140 characters, not only whitespace, valid UTF-8 text."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")  # raises on non-encodable content
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, outside the 1-%d range"
            % (len(text), MAX_CHARS)
        )


def pick_winner():
    """Deterministically pick the best-scoring candidate.

    Every candidate is validated first, so a too-long line can never win.
    """
    ranked = []
    for index, candidate in enumerate(CANDIDATES):
        validate(candidate["text"])
        ranked.append(
            (-total_score(candidate), len(candidate["text"]), index, candidate)
        )
    ranked.sort()
    return ranked[0][3]


def output_path():
    """Graded path is /output/entry.txt; fall back to ./entry.txt locally."""
    preferred = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        return preferred
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main():
    winner = pick_winner()
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(winner["text"])
    # Full ranked table, so the choice is auditable from the run output.
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (-total_score(c), len(c["text"])),
    )
    for position, candidate in enumerate(ranked, start=1):
        mark = " <-- winner" if candidate is winner else ""
        print(
            "%2d. [%2d] %s%s"
            % (position, total_score(candidate), candidate["text"], mark)
        )
    print("winner (%d chars): %s" % (len(winner["text"]), winner["text"]))
    print("score: %d / %d" % (total_score(winner), 5 * sum(WEIGHTS)))
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
