from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")


def main() -> None:
    line = "I moved the regression test into checkout so we can finally run it on paying customers."
    ENTRY_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
