#!/usr/bin/env python3
"""Entry program: copy the rendered broadsheet image to the output directory.

Runs with no network, standard library only (Python 3.13). Both runs write
the exact same bytes because the image ships in the repository.
"""
import os
import pathlib
import shutil


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
