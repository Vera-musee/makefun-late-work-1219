import os
from pathlib import Path

LINE = (
    "I followed a man in an identical coat for six stops before realising "
    "he was not me, and he was heading nowhere near my office."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 160, len(LINE)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
