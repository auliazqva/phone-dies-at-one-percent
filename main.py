"""Phone Dies at 1%: One-Line Joke Contest entry.

Workshop notes
--------------
Fourteen candidates were drafted across the recognisable beats of the
moment (the hurried goodbye text, the brightness panic, bargaining with
the charger, triage-closing apps, memorising codes and directions, the
1%-lasts-forever paradox) and scored against the published judge brief:

  1. unmistakably a joke about a phone dying at 1%
  2. the moment instantly recognisable / lived-in
  3. an unexpected turn
  4. warm and self-recognising, never mocking
  5. tight enough to land in one breath (gate: 1-140 characters)

The winner takes the most universal beat -- the hurried "on my way"
text everyone has sent from the couch -- and turns the phone's death
into the punchline: dying mid-text accidentally makes the ETA honest.
It needs no setup, the panic is in one adverb, and the reveal lands on
the last word.
"""

import os

# (line, recognisable, turn, warmth, tightness) -- each scored 0-5.
CANDIDATES = [
    ("My phone died at 1% while I was frantically typing 'on my way' "
     "— the most honest ETA I've ever sent.", 5, 5, 5, 5),
    ("At 1%, I dimmed my phone until the screen was just a rumour, "
     "then it died and took the rumour with it.", 5, 5, 4, 4),
    ("At 1% I started reading street signs like notifications, "
     "hoping one of them would tell me where I lived.", 4, 5, 5, 4),
    ("My phone at 1% lasts four seconds or a whole bus ride, "
     "and somehow chooses based on how lost I am.", 5, 4, 5, 4),
    ("At 1%, I typed my goodbye text so carefully it became a will: "
     "'tell the group chat I saw the meme.'", 5, 4, 4, 4),
    ("1% battery turns me into a hostage negotiator: "
     "'Stay with me, Maps, we are two turns from home.'", 5, 4, 4, 4),
    ("At 1%, the OTP arrived and I memorised six digits "
     "with my whole soul.", 5, 4, 5, 5),
    ("At 1% I memorised the OTP, the driver's plate and my own "
     "address, then forgot all three in order.", 5, 4, 5, 3),
    ("Nothing humbles you like sprinting for a charger while "
     "whispering 'don't you dare' to a rectangle.", 4, 4, 5, 4),
    ("At 1% I closed every app like I was evacuating a building, "
     "then opened Maps to check I was still in it.", 5, 3, 4, 3),
    ("My phone hit 1% and I started choosing friends by who owned "
     "the right cable.", 5, 4, 4, 5),
    ("At 1% I switched on airplane mode, low power and good "
     "behaviour — it still chose death.", 5, 3, 4, 4),
    ("I whispered 'just one more minute' to my 1% phone like a "
     "movie medic, and it flatlined during the speech.", 5, 4, 4, 3),
    ("At 1% in the checkout queue, I held my phone like a newborn "
     "and prayed the QR code had one scan left.", 5, 3, 5, 3),
]


def pick() -> str:
    """Return the highest-scoring candidate, gate-checked."""
    line = max(CANDIDATES, key=lambda c: sum(c[1:]))[0]
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, gate is 1-140"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    line = pick()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
