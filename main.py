"""Write the make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Salary landed at 7:03. By 7:09 I was empty: £64 for a 'limited drop' hoodie, bought for a photo you never posted."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target is None:
        target = os.environ.get("OUTPUT_DIR")
    if target is None:
        target = "/output"
    output_dir = Path(target)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
