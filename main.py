"""Blink Museum: a four-line pitch for a blink-driven portrait-thief game.

Writes the pitch to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable.
"""

from pathlib import Path

PITCH = (
    "Name: Blink Museum\n"
    "Hook: Blink for prints; each blink grants the thief one swap among six, one decoy fork.\n"
    "Core loop: In the first 30 seconds, six wake; guard one post-prints: trap bounces swaps, chalk dusts prints, bell rings exits. Worn-eye stamps true, others decoys; one slam/blink pre-drying, or re-blink: another swap/fork.\n"
    "Why replay: Right slam reclaims: eyes/magnifier reads ink, nose/UV revives chalk prints, mouth/mirror rewinds swap, prints kept; pick one/blink. Rotating worn feature: re-blink hunts reclaim. Wrong slams tally per feature; two teach forging; forgeries printless. Eyes spring traps empty; nose wipes chalk; mouth rings decoys. Mirror drags trap along swaps. Night 100: ever-held vs tools; forks stack/blink; three right slams (eyes, nose, mouth) or lose your face."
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
