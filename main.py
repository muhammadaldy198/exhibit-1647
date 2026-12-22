"""Write the fridge's exhibit dating line to the grader output file."""

import os

LINE = (
    "Date him: exhibit A is your dumpling "
    "at 2:47 a.m.; he apologizes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("apologizes.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
