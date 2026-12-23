import csv
import importlib.util
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/generate-spbe-docs"
sys.path.insert(0, str(SKILL / "scripts"))


def load(relative, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


validator = load("skills/generate-spbe-docs/scripts/validate_bundle.py", "spbe_validator")


def write_csv(root, filename, rows):
    with (root / filename).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=validator.HEADERS[filename].split(","))
        writer.writeheader()
        writer.writerows(rows)


def fixture(root):
    tables = {
        "evidence.csv": [
            dict(id="E-1", kind="code", source="src/reports.py", locator="create",
                 summary="Input judul divalidasi", observed_at="2026-11-17"),
            dict(id="E-2", kind="executed-test", source="attachments/log.md", locator="U-1",
                 summary="Catatan hasil uji sintetis", observed_at="2026-11-17"),
            dict(id="E-3", kind="user", source="Percakapan sintetis", locator="Konfirmasi",
                 summary="Konfirmasi sintetis untuk tes validator", observed_at="2026-11-17"),
        ],
        "coverage.csv": [
            dict(section="BAB V / Validasi", status="verified", evidence_ids="E-1", note="")
        ],
        "questions.csv": [],
        "uat.csv": [
            dict(id="U-1", requirement_id="REQ-1", module="Laporan", role="Operator",
                 preconditions="Akun uji aktif", test_data="Judul kosong",
                 steps="Kirim judul kosong", expected_result="Input ditolak",
                 acceptance_criteria="Pesan wajib isi; data tidak ditambah",
                 actual_result="Input ditolak", status="pass",
                 tested_at="2026-11-17T10:00:00+07:00", tested_by="Tester sintetis",
                 environment="Lingkungan fixture", evidence_ids="E-2",
                 acceptance_status="pending", acceptance_evidence_ids="")
        ],
        "artifacts.csv": [
            dict(id="D-1", kind="diagram", source_path="diagrams/report.mmd",
                 rendered_path="diagrams/report.svg", caption="Diagram fixture",
                 context="Berkas sintetis untuk memeriksa konsistensi", evidence_ids="E-1")
        ],
    }
    (root / "diagrams").mkdir()
    (root / "diagrams/report.mmd").write_text("flowchart LR\n A-->B\n")
    (root / "diagrams/report.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg"><text x="1" y="10">Fixture</text></svg>'
    )
    (root / "context.md").write_text("# Fixture sintetis\n")
    (root / "document.md").write_text(
        "# Fixture validator\n" +
        "\n".join(f"## BAB {chapter}. Bagian" for chapter in validator.CHAPTERS)
    )
    for filename, rows in tables.items():
        write_csv(root, filename, rows)
    return tables
