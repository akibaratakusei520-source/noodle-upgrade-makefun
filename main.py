#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes exactly one sentence -- the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl -- to
/output/entry.txt.

The upgrade commits to one move: poach an egg in the broth, swirl in
chili crisp, finish with spring onions. The runny yolk is the payoff:
it turns the soup silky, so a 50-cent packet suddenly tastes like a
ramen-bar bowl. Every ingredient is a real thing a home cook has in
the cupboard; nothing is fantasy, nothing needs special sourcing.
"""

import os

# One sentence, 165 characters: inside the 1-180 character gate.
LINE = (
    "Poach an egg in the broth, swirl in chili crisp, and finish with "
    "spring onions \u2014 the runny yolk turns the soup silky and the "
    "packet suddenly tastes like a ramen bar."
)

MAX_CHARS = 180


def main() -> None:
    text = " ".join(LINE.split())
    assert text, "upgrade line must not be empty"
    assert "\n" not in text, "upgrade line must be a single line"
    assert len(text) <= MAX_CHARS, f"upgrade line is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the sentence
    # with no trailing newline so the file holds exactly the sentence.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
