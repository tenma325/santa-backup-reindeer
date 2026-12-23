"""Santa's Backup Reindeer: The One-Line Naming Contest — meet Gerald.

This program introduces Gerald, the backup reindeer nobody has ever
needed. The famous nine get the songs and the sleigh; Gerald gets
storage. He is so rarely called that Santa keeps him bubble-wrapped
beside the good china, in case of an emergency that has never come.

The naming joke works on contrast. A reindeer called Gerald already
sounds like an accountant, and the bubble wrap turns a magical
creature into household overflow, stored carefully next to plates
that also only come out for guests who never arrive. Gerald waits.
The china waits. Both are ready. Neither will be needed.

Running the script writes that single line to /output/entry.txt,
keeping it to one line and within the 160 character limit.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Meet Gerald, the backup reindeer so rarely called that Santa "
    "keeps him bubble-wrapped beside the good china, just in case."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 160


def count_emergency_calls() -> int:
    """Return how many times Gerald has actually been called up."""
    return 0


def build_line(call_count: int) -> str:
    """Assemble the naming line, however quiet Gerald's career is."""
    line = (
        "Meet Gerald, the backup reindeer so rarely called that Santa "
        "keeps him bubble-wrapped beside the good china, just in case."
    )
    assert call_count == 0, "Gerald has never once been needed"
    return line


def storage_report(line: str) -> str:
    """Summarise where the backup reindeer is kept between Christmases."""
    return (
        f"introduction made in {len(line)} characters; storage listed as "
        "bubble wrap, top shelf, beside china that also never gets used"
    )


def gerald_motto() -> str:
    """Record the motto Gerald practises in storage all year."""
    return "stay wrapped, stay ready, and never ask about December"


def china_shelf_note() -> str:
    """Record what the good china thinks of its shelf neighbour."""
    return "the china respects Gerald; both are saved for a day that never comes"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, within the limit."""
    assert "\n" not in line, "the naming line must stay on one line"
    assert len(line) <= CHARACTER_LIMIT, f"too long: {len(line)} characters"
    assert "Gerald" in line, "the line must actually name the reindeer"
    assert gerald_motto().startswith("stay wrapped")


def main() -> None:
    line = build_line(count_emergency_calls())
    assert line == ENTRY_TEXT
    check_line(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(storage_report(line))


if __name__ == "__main__":
    main()
