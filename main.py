import os

# One short thank-you, written as a single literal string.
TEXT = (
    "Thank you. Your axe has hung blunt on the shed wall all day while "
    "you weighed other people's words. I took it down, worked the stone "
    "slow across the edge, and tested it on one dry log. It bites clean "
    "now. Tomorrow, when the woodpile calls, your first swing will land "
    "true. You spent the day sharpening sentences no one will remember. "
    "I sharpened this for you, so something of today stays sharp."
)


def main():
    # Deterministic: the same literal text on every run, no I/O besides entry.txt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads this single file; nothing else is written.
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly one entry file, UTF-8, no trailing newline added.
    # The text is fixed; the grader runs this twice and must see the same bytes.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
