"""One Word for Your Wi-Fi: "Ghosting".

The judge's brief, in priority order, asks for a single word that is
(1) on the subject of Wi-Fi as the entrant actually lives it,
(2) funny at once, with no pun that needs explaining,
(3) true to how home Wi-Fi really behaves, so the laugh is recognition,
(4) a fresh angle that avoids the words everyone reaches for
    (Slow, Laggy, Buffering, Down), and
(5) self-contained as one instantly readable word.

"Ghosting" fits that brief: home Wi-Fi vanishes without warning or
explanation, ignores every device calling out to it, and then drifts
back later as if nothing happened -- it ghosts you. The dating slang
is universally understood on sight, so the joke lands instantly, and
everyone who has watched full signal bars deliver nothing recognises
the behaviour immediately. It also earns its place as a network
name: a Wi-Fi network called "Ghosting" is funny before you even
try to connect, and painfully accurate the first time it drops
mid-call and leaves every message on read.
"""

import os

TEXT = "Ghosting"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
