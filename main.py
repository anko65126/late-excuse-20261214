from pathlib import Path

LINE = (
    "I left 23 minutes early, then navigation rerouted me through a "
    "school zone, two funerals, and a parade honouring one very "
    "confident duck."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
