"""Blink Museum: a four-line pitch for a blink-driven portrait-thief game.

Writes the pitch to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable.
"""

from pathlib import Path

PITCH = (
    "Name: Inherited Drop\n"
    "Hook: You draft two fresh potion ingredients in order, plus the previous patient's essence.\n"
    "Core loop: In the first 30 seconds a knight hiccups, helmet rattling. Draft EMBER, FROST, HONEY essence: serve for 10 coins, glass stops hiccups, mutes him, or re-draft FROST, lose 10 coins, waste HONEY.\n"
    "Why replay: Twelve ingredients make 132 ordered pairs; twelve essences unlocked forever make 1,584 potions. FROST before EMBER makes steam; EMBER before FROST makes glass. HONEY locks steam into song: returning hiccups sing. It locks glass in the chest, muting him. Muted patients take one of three beds until re-cured in opposite order. Patient 100, the queen, must finish her oath: HONEY-locked steam holds, glass mutes, unlocked steam fades."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(PITCH, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
