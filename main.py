"""Your Fridge Writes Your Dating Profile — make.fun entry, final round.

Round 2 ("Greg Is Thriving": 23 frozen burritos, one heroic onion,
Greg the sourdough starter fed before the owner) ranked 486 of
5,037. What worked: first-person fridge voice from word one and a
concrete contents list. This final polish keeps both, drops the
named-dependent angle (neighbours used it too), and lands a sharper
punchline: loyalty proven by everything he refuses to throw away.
Writes exactly one line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output).

Candidates drafted in-session; only the sharpest was built:

1. CHOSEN — loyal to a fault (191 chars):
   "I'm his fridge, and he's loyal to a fault: 41 soy-sauce packets,
   a lemon half in a mug, cheese he calls 'the good cheese' —
   nothing here gets replaced, we just grow old together. Swipe
   right."
   Every item is evidence for the opening claim, the inventory is
   counted and oddly specific, and the twist reframes hoarding as
   devotion — the dating-profile sell is the joke itself.

2. REJECTED — unfinished boundaries (165 chars):
   "Fridge here: 6 eggs, one wedding-cake topper (no wedding), and
   a tub labelled 'DO NOT' with nothing after it — swipe right for
   a man with boundaries he can't finish."
   Strong final phrase, but the topper raises a backstory the line
   never pays off and the owner reads careless, not lovable.

3. REJECTED — love is a reservation (194 chars):
   "I'm his fridge: 18 dumplings he counts twice a day, oat milk
   for a guest who stopped coming in May, and flowers chilling for
   someone he hasn't asked yet — he prepares like love is a
   reservation."
   Sweet and specific, but the punchline is gentle where the brief
   rewards the funniest line first; sad before funny.

The brief's own generic list (wilted greens, three mustards,
mystery container) was avoided on purpose.
"""

import os

LINE = (
    "I'm his fridge, and he's loyal to a fault: 41 soy-sauce packets, "
    "a lemon half in a mug, cheese he calls 'the good cheese' — "
    "nothing here gets replaced, we just grow old together. Swipe right."
)


def check_line(line: str) -> None:
    """Gate self-check: 1-200 chars, one line, fridge voice present."""
    assert 1 <= len(line) <= 200 and line.strip() == line
    assert "\n" not in line
    assert line.startswith("I'm his fridge,"), line


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
