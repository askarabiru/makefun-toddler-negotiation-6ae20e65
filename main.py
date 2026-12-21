from pathlib import Path
from os import environ

TEXT = "I'll eat three peas and go to bed, but the moon reads me one more story first — those are my final terms."


def emit() -> str:
    target = environ.get("MAKEFUN_OUTPUT_DIR", "")
    if target:
        folder = Path(target)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(TEXT + chr(10), encoding="utf-8")
    return TEXT.strip()


if __name__ == "__main__":
    print(emit())
