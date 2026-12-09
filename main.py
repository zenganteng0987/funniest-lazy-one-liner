"""Emit the V2 lazy one-liner for the make.fun entry."""

from pathlib import Path

ENTRY = (
    "I took the lift down 1 floor to collect snacks from downstairs; "
    "12 steps would have counted as cardio."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
