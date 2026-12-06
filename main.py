from pathlib import Path


def main() -> None:
    excuse = "The cache stayed healthy; I only deployed the part of the migration that taught it to forget what healthy means."
    Path("/output/entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
