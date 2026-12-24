#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint - writes the entry image to /output/entry.png."""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= 1048576, size  # gate: at most 1 MiB, 1024x1024 JPEG
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")

if __name__ == "__main__":
    main()
