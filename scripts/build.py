"""Cross-platform XeLaTeX + Biber build script for VividBooK mathematics monograph."""
from __future__ import annotations
import argparse
import os
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def find_bin(name: str) -> str:
    found = shutil.which(name)
    if found:
        return found
    for candidate in (
        Path.home() / "AppData/Local/Programs/MiKTeX/miktex/bin/x64" / f"{name}.exe",
        Path("C:/Program Files/MiKTeX/miktex/bin/x64") / f"{name}.exe",
    ):
        if candidate.exists():
            return str(candidate)
    raise FileNotFoundError(f"{name} not found on PATH.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", nargs="?", choices=["book", "clean"], default="book")
    args = parser.parse_args()
    build_dir = ROOT / "build"
    out_dir = ROOT / "output"
    if args.target == "clean":
        if build_dir.exists():
            shutil.rmtree(build_dir)
        print("Cleaned build/")
        return
    build_dir.mkdir(exist_ok=True)
    out_dir.mkdir(exist_ok=True)
    xelatex = find_bin("xelatex")
    cmd = [xelatex, "-interaction=nonstopmode", "-halt-on-error", "-output-directory=build", "main.tex"]
    subprocess.run(cmd, cwd=ROOT, check=True)
    try:
        biber = find_bin("biber")
        subprocess.run([biber, "--input-directory=build", "--output-directory=build", "main"], cwd=ROOT, check=False)
    except FileNotFoundError:
        pass
    subprocess.run(cmd, cwd=ROOT, check=True)
    subprocess.run(cmd, cwd=ROOT, check=True)
    shutil.copy2(build_dir / "main.pdf", out_dir / "mathematics.pdf")
    print(f"OK: {out_dir / 'mathematics.pdf'}")


if __name__ == "__main__":
    main()
