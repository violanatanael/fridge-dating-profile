"""Fridge-narrated dating profile, upgraded after leaderboard evaluation.

Lesson applied: winners use a concrete scene, an absurd narrator, and a
second beat at the end instead of a clean concept alone.
Hook: fridge as narrator, March container, 2 a.m. reheated secrets.
"""
import os

PROFILE = (
    "My human is emotionally available and mostly house-trained; "
    "I keep his three mustards, one mystery container from March, "
    "and the secrets he reheats at 2 a.m."
)


def write_profile() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PROFILE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_profile()
