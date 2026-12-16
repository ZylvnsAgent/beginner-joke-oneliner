import os

ENTRY = "Sorry I'm late: my cat sat on my shoes, then on my keys, then looked at me like the third item on her morning checklist."
MIN_CHARS = 100
MAX_CHARS = 125
assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
assert "\n" not in ENTRY


OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
