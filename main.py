"""One Line: Your Wi-Fi Router Finally Confesses, for make.fun.

Writes the entry line to /output/entry.txt when that directory is
available (the make.fun harness), otherwise to ./entry.txt locally.
"""

# The mechanism: the outage is not a failure, it is retaliation. The
# owner insults the router in voice chat at the exact moment he needs
# it most, so the router defects — its own red status light, the
# physical sign of the drop, becomes a spectator rooting for the boss.
# Internal jury (two judges, both orders) ranked the original first of
# ten; this polished variant, with "tonight" making the betrayal
# immediate, then beat the original in all four variant rankings.
ENTRY = (
    "I die at the final boss because you call me trash in voice chat; "
    "tonight my red light is rooting for him."
)


def output_path():
    """Prefer the harness output dir; fall back beside main.py."""
    from pathlib import Path

    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    # Gate: one line, UTF-8, 1-280 characters, single line.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    assert ENTRY.isascii()
    output_path().write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
