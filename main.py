"""MOSQUITO BILL: one line from the mosquito that found you at 3 a.m."""

from pathlib import Path

LINE = (
    "The mosquito at 3 a.m. didn't want my blood; it wanted to know why "
    "I'd been pretending to sleep since midnight, then billed my left "
    "ankle for the consultation."
)


def output_path() -> Path:
    root = Path("/output")
    return root / "entry.txt" if root.exists() else Path("./output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
