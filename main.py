import os

ENTRY = "Sorry I'm late: my cat sat on my shoes, then on my keys, then looked at me like the third item on her morning checklist."
MIN_CHARS = 100
MAX_CHARS = 125
assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
assert "\n" not in ENTRY


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
