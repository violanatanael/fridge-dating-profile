"""Your fridge writes your dating profile: one line to /output/entry.txt."""
import os

LINE = "Emotionally available, keeps three mustards and one mystery container, seeks someone who finishes leftovers instead of starting new ones."

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(os.path.join(out, "entry.txt"), 0o644)

if __name__ == "__main__":
    main()
