from pathlib import Path


def main() -> None:
    excuse = "The cron job followed my 03:00 runbook exactly; I forgot to mark the part where it deletes production as fictional."
    Path("/output/entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
