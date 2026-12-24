"""Ceramic Pen Holder Dreams: the mug texts at 3 PM.

Gate: /output/entry.txt, UTF-8, 1-159 characters.
Judge order: a witty text from an empty desk mug at 3 PM
begging a refill; one clear beat with a specific detail;
clean office humor; a desperate, dramatic mug voice; tight
and punchy. Drafts are scored in that order. The winner's
beat is identity loss: unfilled, the mug has been demoted
to holding pens, and its only leverage is reply-all.
"""

import os

# (text, subject, beat, clean, voice, tight)
DRAFTS = [
    (
        "3:01 PM. It's me, your mug. Empty since standup, "
        "I'm a ceramic pen holder holding two pens and "
        "losing hope. Refill me before I reply-all.",
        5, 5, 5, 5, 5,
    ),
    (
        "hi. it's your mug. i've held two pens and a "
        "paperclip since lunch and frankly i'm losing my "
        "identity. coffee. now. please.",
        4, 5, 5, 5, 4,
    ),
    (
        "Day 1 of being empty: the sticky notes respect me "
        "less. Send coffee before I become a succulent pot.",
        4, 4, 5, 4, 5,
    ),
    (
        "You said 'one more email' at noon. It is 3 PM. "
        "I am a mug, not a monument. Refill accordingly.",
        5, 4, 5, 4, 5,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_text():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    text = ranked[0][0]
    assert 1 <= len(text) <= 159, len(text)
    assert "\n" not in text
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
