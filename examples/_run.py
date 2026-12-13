"""Shared entry point: python xrd.py  ->  examples/out/xrd.{png,pdf,svg,tiff}"""
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import originstyle  # noqa: E402,F401


def main(name, make, **kw):
    originstyle.use(**kw)
    fig = make()
    originstyle.check(fig)
    for p in originstyle.export(fig, pathlib.Path(__file__).parent / "out" / name):
        print("wrote", os.path.relpath(p).replace(os.sep, "/"))
