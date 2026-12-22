"""Your fridge writes your dating profile: one line to /output/entry.txt."""
import os

LINE = "My human is emotionally available and mostly house-trained; I keep his three mustards, one mystery container from March, and the secrets he reheats at 2 a.m."

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(os.path.join(out, "entry.txt"), 0o644)

if __name__ == "__main__":
    main()
