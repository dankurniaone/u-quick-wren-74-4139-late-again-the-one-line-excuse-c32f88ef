"""Late Again: The One-Line Excuse-Off.

Writes one excuse for arriving late to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: one sentence, 1-140 chars, UTF-8.

Tournament (specificity / surprise / freshness, max 15), scored against the
judge brief (laugh first, believability second; stock traffic/alarm/bus
lines must be twisted new; one short sentence):
  C1 housewarming 13/15 - sat-nav to a 2019 housewarming, stayed to be polite
  C2 lift vows    13/15 - 40 min stuck with a man practising wedding vows
  C3 phone snooze 12/15 - alarm is a stock line; phone snoozing itself is thin
  C4 goose        14/15 - goose owns the bike lane at 8:12; goose meme costs freshness
  C5 neighbour    10/15 - locked gate, weak ending, no punchline
  C6 cat bus      15/15 - bus stops for a cat, cat boards, nobody asks for a ticket
  C6b 8:04 bus    15/15 - same as C6 plus the 8:04 timestamp, tighter (100 chars)
  C7 detour       13/15 - 20-min detour back to my own front door, soft landing
  C8 driver quote 13/15 - 'no cats without tickets', slower kicker than C6b
Winner: C6b. Beat 1 is a concrete scene (8:04 bus, a cat boards);
beat 2 reverses power (the passengers defer to the cat).
Verified: output is exactly C6b, 100 chars, one sentence, inside the
1-140 gate. Maximize pass: challengers C4 (14) and C1/C2/C7/C8 (13)
could not beat it; a second pass found nothing better.
"""

import os
import sys

CANDIDATES = [
    ("My sat-nav sent me to a housewarming party for a couple who moved out in 2019, and I stayed to be polite.", 13),
    ("The lift stopped between floors for 40 minutes with a man practising his wedding vows, and I could not leave mid-ceremony.", 13),
    ("I set three alarms; all three went off, and my phone helpfully snoozed itself for two hours while I was in the shower.", 12),
    ("A goose claimed the bike lane at 8:12, and I am not the kind of person who argues with a goose before coffee.", 14),
    ("My neighbour locked the gate with my keys inside the flat, then went to work, so I waited for a locksmith and his apology.", 10),
    ("The bus stopped for a cat, the cat boarded, and nobody on the bus was brave enough to ask it for a ticket.", 15),
    ("The 8:04 bus stopped for a cat, the cat boarded, and nobody was brave enough to ask it for a ticket.", 15),
    ("I followed a detour sign for 20 minutes and ended up back at my own front door, so I started again from there.", 13),
    ("The bus driver said 'no cats without tickets,' the cat sat down anyway, and we all just agreed it lives here now.", 13),
]


def main():
    # Highest tournament score wins; ties break to the shorter line.
    line = min(CANDIDATES, key=lambda c: (-c[1], len(c[0])))[0]
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
