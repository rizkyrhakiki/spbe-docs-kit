import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from support import ROOT, SKILL, load, validator


scaffolder = load("skills/generate-spbe-docs/scripts/scaffold_bundle.py", "spbe_scaffolder")
installer = load("scripts/install_skill.py", "spbe_installer")
packager = load("scripts/package_skill.py", "spbe_packager")
checker = load("scripts/check_repository.py", "spbe_checker")


class ToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_scaffold_starts_unknown_without_results(self):
        import csv
        output = scaffolder.scaffold(self.root / "draft", "Demo App", "2026-11-17")
        errors, warnings = validator.validate(output)
        self.assertEqual(errors, [])
        self.assertTrue(warnings)
        self.assertTrue(validator.validate(output, final=True)[0])
        with (output / "coverage.csv").open() as handle:
            rows = list(csv.DictReader(handle))
        self.assertTrue(rows)
        self.assertEqual({row["status"] for row in rows}, {"unknown"})
        self.assertEqual((output / "uat.csv").read_text().count("\n"), 1)

    def test_scaffold_does_not_overwrite(self):
        output = self.root / "draft"
        output.mkdir()
        marker = output / "keep.txt"
        marker.write_text("preserve")
        with self.assertRaises(FileExistsError):
            scaffolder.scaffold(output, "Demo App")
        self.assertEqual(marker.read_text(), "preserve")

    def test_scaffold_validates_name_and_date(self):
        for name in ("", "line\nbreak"):
            with self.assertRaises(ValueError):
                scaffolder.scaffold(self.root / "draft", name)
        with self.assertRaises(ValueError):
            scaffolder.scaffold(self.root / "draft", "Demo", "invalid")

    def test_cli_works_outside_repository(self):
        output = self.root / "folder with spaces"
        result = subprocess.run(
            [sys.executable, str(SKILL / "scripts/scaffold_bundle.py"),
             "--name", "Demo", "--output", str(output)],
            cwd=self.root, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        result = subprocess.run(
            [sys.executable, str(SKILL / "scripts/validate_bundle.py"), str(output), "--quiet"],
            cwd=self.root, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("CATATAN:", result.stdout)

    def test_install_symlink_is_idempotent(self):
        destination = self.root / "skills"
        target = installer.install(SKILL, destination)
        self.assertTrue(target.is_symlink())
        self.assertEqual(target.resolve(), SKILL.resolve())
        self.assertEqual(installer.install(SKILL, destination), target)

    def test_install_copy_is_self_contained(self):
        target = installer.install(SKILL, self.root / "skills", copy=True)
        self.assertFalse(target.is_symlink())
        self.assertTrue((target / "assets/document-template.md").is_file())
        self.assertTrue((target / "scripts/scaffold_bundle.py").is_file())
        result = subprocess.run(
            [sys.executable, str(target / "scripts/scaffold_bundle.py"), "--name", "Copied",
             "--output", str(self.root / "copied-draft")],
            cwd=self.root, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_install_preserves_existing_destination(self):
        target = self.root / "skills" / SKILL.name
        target.mkdir(parents=True)
        (target / "marker.txt").write_text("keep")
        with self.assertRaises(FileExistsError):
            installer.install(SKILL, target.parent)
        self.assertEqual((target / "marker.txt").read_text(), "keep")

    def test_default_install_path_respects_configuration(self):
        with patch.dict(os.environ, {"CODEX_HOME": str(self.root / "agent-home")}):
            self.assertEqual(installer.default_destination(), self.root / "agent-home/skills")

    def test_package_excludes_bytecode_and_keeps_runtime_files(self):
        source = self.root / "demo-skill"
        source.mkdir()
        (source / "SKILL.md").write_text("# Fixture")
        (source / "__pycache__").mkdir()
        (source / "__pycache__/bad.pyc").write_bytes(b"cache")
        (source / ".env").write_text("DEMO=not-a-runtime-asset\n")
        output = self.root / "release.zip"
        count = packager.package(source, output)
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(archive.namelist(), ["demo-skill/SKILL.md"])
        self.assertEqual(count, 1)

    def test_package_rejects_symlinks(self):
        source = self.root / "demo-skill"
        source.mkdir()
        (source / "SKILL.md").write_text("# Fixture")
        (source / "external").symlink_to(ROOT / "README.md")
        with self.assertRaises(ValueError):
            packager.package(source, self.root / "release.zip")

    def test_repository_metadata_and_references(self):
        self.assertEqual(checker.check(), [])


if __name__ == "__main__":
    unittest.main()
