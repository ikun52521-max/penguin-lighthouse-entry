"""One penguin on the night shift, keeping a tiny lighthouse lit."""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("penguin.jpg")


def main() -> None:
    assert SOURCE.is_file() and SOURCE.stat().st_size <= 1_048_576
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out)


if __name__ == "__main__":
    main()
