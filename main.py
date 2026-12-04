import os
from pathlib import Path

TEXT = "Cat, $9 a month life insurance covering all nine lives, no medical exam, first month free — curiosity has already used eight."
# The pitch is the whole entry: a real offer, priced and covered, closing on the count.


def main() -> None:
    assert 1 <= len(TEXT) <= 199
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
