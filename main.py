"""Entry runner for news-image-20261128 (v48).

Copies the pre-rendered newspaper image entry.png that sits next to
this file into /output/entry.png. Pure Python standard library only,
no third-party packages, no network access.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png not found next to main.py: " + source)
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print("wrote", target, size, "bytes")


if __name__ == "__main__":
    main()
