"""Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being human (122
characters, 18 whitespace tokens including the dash and the closing
star rating, so inside the 25-word brief and the 1-180 character
gate) to /output/entry.txt. Pure standard library; no network, no
input, no randomness, so every run writes the same line.

Why this line, against the judge brief (funniness first, then the
single sentence closing with a star rating, then a fresh angle on
everyday human life, then economy of words): it reviews the human
as shipped hardware in one contrast — "excellent eyes, terrible
storage" — then proves the storage complaint with two specific,
opposite failures everyone recognises: a name deleted
mid-introduction, while every cringe since 2009 is kept "in 4K".
The joke is the asymmetry of memory, not a generic list of adult
annoyances, and the dated, high-resolution cringe archive is the
payoff in the last three words before the rating. Three stars is
the honest disappointed-customer verdict: the eyes really are
excellent, the storage really is not.

Drafts rejected (seven alternatives drafted and compared):
"Great graphics, terrible battery life, requires eight hours of
charging daily and still complains about being tired" (122 chars —
clean product voice, but the battery/sleep gag is the most obvious
angle in the field); "Came with no manual, back pain at thirty,
and a brain that replays embarrassing moments at 3 a.m." (104 —
economical, but no-manual and 3 a.m. replay are both stock jokes);
"Subscription includes knees that announce weather, passwords for
everything, and sleep sold separately every night" (121, only 16
tokens — fresh subscription frame, but three unrelated list items
with no single payoff); "Beautiful design, but the trial version
includes rent, Mondays, group chats, and a lower back with no
warranty" (117 — relatable, yet rent/Mondays/back-pain is the
generic adulthood list many entries will share); "Loved the free
trial, but adulthood charges rent, taxes, back pain, and group
chats without an unsubscribe button" (120 — the unsubscribe button
is a good closer, but the list before it is again generic);
"Five-star sunsets and snacks; docked three stars for rent,
passwords, and a brain buffering through every introduction" (125 —
the rating arithmetic is neat, but sunsets-and-snacks praise is
soft and the sentence explains its own rating); "Beautiful planet,
wonderful snacks, but I signed up for existence and got passwords,
Mondays, and knees with sound effects" (129 — knees with sound
effects is funny, but at 20 tokens it is the longest and the
setup spends words the winner spends on the payoff).
"""

import os

LINE = (
    "Being human: excellent eyes, terrible storage — forgets names "
    "mid-introduction, keeps every cringe since 2009 in 4K: ★★★☆☆"
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Hold the line to the gate, then to the brief.

    Gate: UTF-8 text of 1-180 characters, not only white space, one
    line. Brief, as content checks that only add to the gate: a
    single sentence (no sentence-ending punctuation before the
    rating), at most 25 words, closing with the five-star-scale
    rating, and every load-bearing fragment kept — the product
    being reviewed, the eyes/storage contrast, the deleted name,
    and the 4K cringe archive. A future edit that drops any of
    these fails here instead of quietly weakening the entry.
    """
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, gate is 1-180")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    if len(line.split()) > 25:
        raise ValueError(f"line is {len(line.split())} words, brief is 25 max")
    if any(mark in line for mark in ".!?"):
        raise ValueError("single sentence: no sentence-ending punctuation")
    if not line.endswith(": ★★★☆☆"):
        raise ValueError("line must close with its star rating")
    required = (
        "Being human:",
        "excellent eyes, terrible storage",
        "forgets names mid-introduction",
        "keeps every cringe since 2009 in 4K",
    )
    for fragment in required:
        if fragment not in line:
            raise ValueError(f"line lost a load-bearing fragment: {fragment!r}")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
