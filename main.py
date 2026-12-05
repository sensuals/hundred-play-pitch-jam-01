"""Hundred-Play Pitch Jam entry: writes one four-line game pitch."""

from pathlib import Path

PITCH = (
    "Name: Last Lantern Ferry\n"
    "Hook: You pilot a tiny ferry that carries one lit lantern across a dark river, and every crossing the current shuffles the rocks into a new maze.\n"
    "Core loop: In the first 30 seconds you tap to paddle, dodge the first rock, catch a drifting spark to relight your lantern, and dock before it dies.\n"
    "Why replay: Each run deals a new rock layout, spark route and passenger request, so the safe line you memorised stops working and a cleaner, faster crossing is always one run away.\n"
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
