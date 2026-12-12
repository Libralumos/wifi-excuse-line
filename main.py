from pathlib import Path

SETUP = "I saw the microwave, the baby monitor, and your 4K call."
PUNCHLINE = "I chose peace."
EXCUSE = SETUP + " " + PUNCHLINE


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
