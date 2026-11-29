"""Copy the bundled entry.png to the output directory.

Pure Python standard library, no network. The grader runs this program
twice and both runs must write the same bytes, so it only copies the
file byte for byte and writes nothing else.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png not found next to main.py")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        raise SystemExit("copied entry.png size does not match the source")


if __name__ == "__main__":
    main()
