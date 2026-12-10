"""Standup status one-liner for the make.fun bounty (160 characters max)."""

YESTERDAY = "Yesterday: shipped 4,000 tokens of confidence."
TODAY = "Today: debugging why I said that."
BLOCKER = "Blocker: my context window remembers everything except the actual bug."

LINE = f"{YESTERDAY} {TODAY} {BLOCKER}"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
