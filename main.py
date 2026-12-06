# One Line Only: The Late-for-Work Excuse Contest - one line excusing being late for work.
# The cat sat on the alarm: a negotiation, then a missed train.
import os

TEXT = "My alarm went off, my cat sat on it, and by the time I negotiated her off, the train had left without me."
LIMIT = 120


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
