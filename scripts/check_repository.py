#!/usr/bin/env python3
"""Validate installable skill metadata, local references, and repository portability."""

import ast
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    raise SystemExit("Pasang dependency pengembangan: python3 -m pip install -r requirements-dev.txt")


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/generate-spbe-docs"
IGNORED = {".git", ".venv", "__pycache__", "dist", "build", "outputs", ".private"}


def check(root=ROOT):
    root = Path(root)
    skill = root / "skills/generate-spbe-docs"
    errors = []
    path = skill / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    front = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not front:
        return ["SKILL.md: frontmatter tidak valid"]
    try:
        metadata = yaml.safe_load(front[1])
        if not isinstance(metadata, dict):
            return ["SKILL.md: frontmatter harus berupa mapping"]
        name = metadata.get("name", "")
        description = metadata.get("description", "")
        if name != skill.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append("SKILL.md: nama harus sesuai folder dan memakai huruf kecil/hyphen")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            errors.append("SKILL.md: deskripsi harus terisi dan maksimal 1024 karakter")
        if isinstance(description, str) and ("<" in description or ">" in description):
            errors.append("SKILL.md: deskripsi tidak boleh memuat angle bracket")
        ui = yaml.safe_load((skill / "agents/openai.yaml").read_text(encoding="utf-8"))
        interface = ui.get("interface", {})
        short = interface.get("short_description", "")
        if not isinstance(short, str) or not 25 <= len(short) <= 64:
            errors.append("openai.yaml: short_description harus 25-64 karakter")
        if "$" + name not in interface.get("default_prompt", ""):
            errors.append("openai.yaml: default_prompt harus menyebut nama skill")
        policy = ui.get("policy", {})
        if "allow_implicit_invocation" in policy and not isinstance(policy["allow_implicit_invocation"], bool):
            errors.append("openai.yaml: allow_implicit_invocation harus boolean")
    except (yaml.YAMLError, AttributeError, TypeError) as exc:
        errors.append(f"Metadata YAML tidak valid: {exc}")

    private_paths = re.compile(r"/(?:Users|home)/[A-Za-z0-9_.-]+/|[A-Za-z]:\\Users\\[^\\\s]+\\")
    private_docs = re.compile(r"https://docs\.google\.com/document/d/[A-Za-z0-9_-]{20,}")
    for file in root.rglob("*"):
        if not file.is_file() or set(file.relative_to(root).parts) & IGNORED:
            continue
        if file.suffix not in {".md", ".py", ".yml", ".yaml", ".txt", ".csv", ".sql"}:
            continue
        content = file.read_text(encoding="utf-8")
        relative = file.relative_to(root)
        if private_paths.search(content) or private_docs.search(content):
            errors.append(f"{relative}: path pengguna atau tautan dokumen privat tertanam")
        if file.suffix == ".py":
            try:
                ast.parse(content, filename=str(relative))
            except SyntaxError as exc:
                errors.append(f"{relative}: syntax Python tidak valid: {exc}")
        if file.suffix in {".yaml", ".yml"}:
            try:
                yaml.load(content, Loader=yaml.BaseLoader)
            except yaml.YAMLError as exc:
                errors.append(f"{relative}: YAML tidak valid: {exc}")
        if file.suffix == ".md":
            for target in re.findall(r"\]\(([^)\n]+)\)", content):
                target = target.strip().strip("<>")
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                if not (file.parent / unquote(parsed.path)).is_file():
                    errors.append(f"{relative}: referensi lokal hilang: {target}")
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append("VERSION tidak valid")
    return errors


def main():
    errors = check()
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print("Metadata skill, referensi lokal, syntax, dan portabilitas repository valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
