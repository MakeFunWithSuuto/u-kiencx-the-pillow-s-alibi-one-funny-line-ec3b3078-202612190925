import os

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

# The pillow's alibi, spoken by the pillow itself. Gate: 1-160 characters.
LINE = (
    "You're late because I held you? You told me about Brenda at 3 a.m. with your face in me, "
    "and I've never told a soul. Ask again and that streak ends."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
