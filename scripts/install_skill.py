#!/usr/bin/env python3
"""Install a repository skill using a symlink or standalone copy."""

import argparse
import os
import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_SOURCE = REPO_ROOT / "skills/generate-spbe-docs"


def default_destination():
    configured = os.environ.get("CODEX_HOME")
    skill_home = Path(configured).expanduser() if configured else Path.home() / ".codex"
    return skill_home / "skills"


def install(source, destination, copy=False):
    source = Path(source).resolve()
    if not (source / "SKILL.md").is_file():
        raise ValueError(f"Sumber skill tidak valid: {source}")
    destination = Path(destination).expanduser()
    target = destination / source.name
    if target.is_symlink() and target.resolve() == source:
        return target
    if target.exists() or target.is_symlink():
        raise FileExistsError(f"Skill tujuan sudah ada, tidak ditimpa: {target}")
    destination.mkdir(parents=True, exist_ok=True)
    if copy:
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    else:
        target.symlink_to(source, target_is_directory=True)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=default_destination(),
                        help="Folder induk skill, bukan folder nama skill")
    parser.add_argument("--copy", action="store_true", help="Salin berkas sebagai ganti symlink")
    args = parser.parse_args()
    try:
        target = install(SKILL_SOURCE, args.dest, args.copy)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")
    print(f"Skill tersedia di: {target}")


if __name__ == "__main__":
    main()
