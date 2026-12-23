#!/usr/bin/env python3
"""Package only runtime skill files in a portable ZIP archive."""

import argparse
import re
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills/generate-spbe-docs"


def package(source, output):
    source = Path(source).resolve()
    output = Path(output)
    if not (source / "SKILL.md").is_file():
        raise ValueError("Sumber skill tidak memiliki SKILL.md")
    files = []
    for path in sorted(source.rglob("*")):
        parts = path.relative_to(source).parts
        if "__pycache__" in parts or path.suffix == ".pyc" or any(part.startswith(".") for part in parts):
            continue
        if path.is_symlink():
            raise ValueError(f"Symlink tidak boleh dibundel: {path.relative_to(source)}")
        if path.is_file():
            files.append(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, Path(source.name) / path.relative_to(source))
    return len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Lokasi ZIP keluaran")
    args = parser.parse_args()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        parser.error("VERSION harus memakai format x.y.z")
    output = args.output or ROOT / "dist" / f"generate-spbe-docs-v{version}.zip"
    try:
        count = package(SOURCE, output)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")
    print(f"{count} berkas skill dikemas: {output}")


if __name__ == "__main__":
    main()
