"""What the Fridge Grumbles at 2 AM — a one-line judged artifact.

The joke gives the fridge a petty, years-old grudge instead of a stock
midnight-snack complaint: it hums all night keeping the owner's 2019
baking soda cold, yet still gets blamed for a smell that was never its
fault. It has been counting, too — the salmon is on day nine — and that
accusation is saved for the final clause so the punchline lands in a
single pass.
"""

from pathlib import Path

# 135 characters: inside the 1-139 gate, one line, fridge's own voice.
LINE = (
    "I hum at 37° all night keeping your 2019 baking soda cold; at "
    "2 AM you blame me for the smell — your salmon's on day nine, growing fur."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, f"line must be 1-139 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    # The judge reads /output/entry.txt; fall back to a local output
    # directory when /output is not writable (e.g. running by hand).
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
        except OSError:
            continue
        print(f"wrote {len(LINE)} characters to {target}")
        return
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
