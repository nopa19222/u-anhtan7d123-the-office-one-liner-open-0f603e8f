"""One office joke, written to /output/entry.txt.

The joke: a deadline moved up to "motivate" the team backfires in the
most office way possible -- the team gets motivated, just not about the work.
"""
import os

LINE = (
    "We moved the deadline up to motivate the team. It worked: now "
    "they're motivated to update their resumes."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280 gate"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
