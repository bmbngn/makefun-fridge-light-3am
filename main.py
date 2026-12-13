#!/usr/bin/env python3
"""Fridge-light 3 a.m. one-liner, written to /output/entry.txt.

Competition: u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d
Gate: UTF-8 text, 1-160 characters, one line spoken by the fridge light
at 3 a.m. while somebody stands at the open door eating a leftover.

Design against the published judge brief, in its order:
1. A funny fridge-light line about a 3 a.m. leftover and its excuse.
   The light narrates in first person ("I'm basically an accomplice
   now"), the timestamp opens the line, and the whole scene is the
   open-door moment the brief describes.
2. Concrete leftover. Not "a snack": the leftover meatloaf, a food
   nobody eats at 3 a.m. for joy, which is why it needs an excuse.
3. A mumbled excuse you can hear. "Just checking it's still good" is
   the exact sentence real people say mid-bite, and "third night
   running" proves it is a ritual, not an inspection: nobody checks
   the same meatloaf three nights in a row for science.
4. Breakfast blame named. The cat gets blamed at breakfast — a pet,
   innocent, and unable to testify either, which quietly rhymes with
   the light's own position.
5. Final clause turns the line. The light stops being the witness
   and confesses complicity: after three nights of illuminating the
   crime and saying nothing, "basically an accomplice" is the honest
   job title. The reluctant "basically" is the deadpan.

154 of the allowed 160 characters; every clause carries one of the
five criteria and none is decoration. The full candidate set (32
lines), script-verified counts, scores, shortlist reasoning, and the
six-variant revision pass live in selection.md beside this repository.

Revision notes (second pass over this file):
- The runner-up was the birthday-cake line ("she's 'evening out' her
  son's leftover birthday cake, will blame Grandma at breakfast —
  I'm the only witness, and I can't testify", 138 chars). Its excuse
  is superb, but its light stays innocent. The winner's light is
  corrupted by three nights of watching, and a narrator implicating
  itself is the stronger final-clause turn (criterion 5).
- Shorter variants were tested and rejected: dropping "he's" saves
  characters but loses the eater as subject of both the eating and
  the blaming; "again" is weaker evidence than "third night
  running"; "accomplice with a bulb" is wordplay for its own sake,
  which the brief explicitly discounts.
- The em-dash parenthesis is the light's aside, the semicolon is the
  verdict. Punctuation carries the deadpan timing so no extra words
  are spent on "meanwhile" or "honestly".
- The cat is the right blame target: a pet cannot deny it, which
  mirrors the light, who cannot testify. Both silent parties know.
- A self-check below re-verifies the gate (<=160 chars), the single
  line, and the required ingredients (3 a.m., a named leftover, a
  quoted excuse, breakfast blame) before anything is written.
"""

import os

LINE = (
    "3 a.m.: he's 'just checking' the leftover meatloaf is still good "
    "— third night running — will blame the cat at breakfast; I'm "
    "basically an accomplice now."
)


def check(line: str) -> None:
    """Fail loudly rather than submit an out-of-form line."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"gate is 1-160 chars, got {len(line)}"
    for required in ("3 a.m.", "leftover meatloaf", "just checking",
                     "blame the cat at breakfast"):
        assert required in line, f"line must contain {required!r}"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
