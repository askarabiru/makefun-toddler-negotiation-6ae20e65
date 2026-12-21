import os

TERMS = "I'll eat three peas and go to bed, but the moon reads me one more story first — those are my final terms."


def deliver() -> None:
    print(TERMS.strip())
    folder = os.getenv("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TERMS + "\n")


if __name__ == "__main__":
    deliver()
