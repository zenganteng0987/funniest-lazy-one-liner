"""Write the lazy one-liner entry to /output/entry.txt."""

import os

LINE = (
    "My laundry chair holds 14 shirts, so I bought a second chair — "
    "not for guests, just to give the first one a day off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
