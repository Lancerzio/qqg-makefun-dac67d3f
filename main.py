from pathlib import Path


def main() -> None:
    line = "I moved the regression test into checkout so we can finally run it on paying customers."
    Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
