import os

LINE = ("At 4:57 you asked for one copy, then pressed print nine times. "
        "I wasn't slow; I was counting which of us panicked first.")


def main():
    """Write the one-line defence exactly as judged."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
