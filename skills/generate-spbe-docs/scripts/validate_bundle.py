#!/usr/bin/env python3
"""Check SPBE bundle consistency; does not certify content or compliance."""

import argparse
import csv
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit


HEADERS = {
    "evidence.csv": "id,kind,source,locator,summary,observed_at",
    "coverage.csv": "section,status,evidence_ids,note",
    "questions.csv": "id,sections,question,answer,status,evidence_ids",
    "uat.csv": (
        "id,requirement_id,module,role,preconditions,test_data,steps,expected_result,"
        "acceptance_criteria,actual_result,status,tested_at,tested_by,environment,"
        "evidence_ids,acceptance_status,acceptance_evidence_ids"
    ),
    "artifacts.csv": "id,kind,source_path,rendered_path,caption,context,evidence_ids",
}
CHAPTERS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
RENDER_TYPES = IMAGE_TYPES | {".pdf"}


def validate(root, final=False):
    root = Path(root).resolve()
    errors, warnings = [], []
    tables = {}

    def issue(message, incomplete=False):
        (warnings if incomplete and not final else errors).append(message)

    def iso_date(value, label):
        try:
            datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            issue(f"{label}: tanggal ISO tidak valid: {value!r}")

    def local_file(value, label):
        if not value:
            issue(f"{label}: path kosong")
            return None
        relative = Path(value)
        path = (root / relative).resolve()
        if relative.is_absolute() or not path.is_relative_to(root):
            issue(f"{label}: gunakan path relatif di dalam bundle")
        elif not path.is_file() or path.stat().st_size == 0:
            issue(f"{label}: file tidak ada atau kosong: {value}")
        else:
            return path
        return None

    if not root.is_dir():
        return [f"Folder bundle tidak ditemukan: {root}"], []

    for filename, header in HEADERS.items():
        path = root / filename
        if not path.is_file():
            issue(f"{filename}: file wajib belum ada")
            tables[filename] = []
            continue
        try:
            with path.open(encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle, strict=True)
                missing = set(header.split(",")) - set(reader.fieldnames or [])
                if missing:
                    issue(f"{filename}: kolom hilang: {', '.join(sorted(missing))}")
                rows = []
                for number, row in enumerate(reader, 2):
                    if None in row:
                        issue(f"{filename}:{number}: jumlah nilai melebihi header")
                    rows.append({k: (v or "").strip() for k, v in row.items() if k is not None})
                tables[filename] = rows
        except (OSError, UnicodeError, csv.Error) as exc:
            issue(f"{filename}: tidak dapat dibaca: {exc}")
            tables[filename] = []

    for filename in ("document.md", "context.md"):
        path = root / filename
        if not path.is_file() or not path.stat().st_size:
            issue(f"{filename}: file wajib tidak ada atau kosong")

    for filename, rows in tables.items():
        key = "section" if filename == "coverage.csv" else "id"
        seen = set()
        for row in rows:
            value = row.get(key, "")
            if not value or value in seen:
                issue(f"{filename}: {key} kosong/duplikat: {value!r}")
            seen.add(value)

    evidence = {row.get("id"): row for row in tables["evidence.csv"] if row.get("id")}

    def refs(row, field, label, required=False):
        ids = [item.strip() for item in row.get(field, "").split(";") if item.strip()]
        if required and not ids:
            issue(f"{label}: {field} wajib diisi")
        for item in ids:
            if item not in evidence:
                issue(f"{label}: bukti tidak ditemukan: {item}")
        return [evidence[item] for item in ids if item in evidence]

    def require(row, fields, label):
        for field in fields:
            if not row.get(field):
                issue(f"{label}: {field} wajib diisi")

    for row in tables["evidence.csv"]:
        label = f"evidence {row.get('id')}"
        if row.get("kind") not in {"code", "runtime", "document", "user", "executed-test"}:
            issue(f"{label}: kind tidak dikenal")
        require(row, ["source", "summary", "observed_at"], label)
        if row.get("observed_at"):
            iso_date(row["observed_at"], label)

    for row in tables["coverage.csv"]:
        label = f"coverage {row.get('section')}"
        status = row.get("status")
        if status not in {"verified", "derived", "unknown", "not-met", "not-applicable", "proposed"}:
            issue(f"{label}: status tidak dikenal")
        refs(row, "evidence_ids", label, status in {"verified", "derived"})
        if status not in {"verified", "derived"}:
            require(row, ["note"], label)
        if status == "unknown":
            issue(f"{label}: informasi belum diketahui", incomplete=True)

    for row in tables["questions.csv"]:
        label = f"question {row.get('id')}"
        status = row.get("status")
        require(row, ["sections", "question"], label)
        sources = refs(row, "evidence_ids", label)
        if status == "open":
            issue(f"{label}: pertanyaan masih terbuka", incomplete=True)
        elif status in {"answered", "deferred"}:
            require(row, ["answer"], label)
            if not any(source.get("kind") in {"user", "document"} for source in sources):
                issue(f"{label}: jawaban/penundaan memerlukan bukti user/document")
        else:
            issue(f"{label}: status tidak dikenal")

    for row in tables["uat.csv"]:
        label = f"UAT {row.get('id')}"
        status = row.get("status")
        require(row, ["requirement_id", "module", "role", "preconditions", "steps",
                      "expected_result", "acceptance_criteria"], label)
        sources = refs(row, "evidence_ids", label)
        if status in {"pass", "fail"}:
            require(row, ["actual_result", "tested_at", "tested_by", "environment"], label)
            if row.get("tested_at"):
                iso_date(row["tested_at"], label)
            if not any(source.get("kind") == "executed-test" for source in sources):
                issue(f"{label}: hasil uji memerlukan bukti executed-test")
        elif status == "not-run":
            if any(row.get(field) for field in ["actual_result", "tested_at", "tested_by"]):
                issue(f"{label}: not-run tidak boleh memiliki metadata hasil pelaksanaan")
            warnings.append(f"{label}: skenario belum dieksekusi")
        elif status in {"blocked", "not-applicable"}:
            require(row, ["actual_result"], label)
            if status == "blocked":
                issue(f"{label}: pengujian terhalang", incomplete=True)
        else:
            issue(f"{label}: status tidak dikenal")
        acceptance = row.get("acceptance_status")
        approval = refs(row, "acceptance_evidence_ids", label)
        if acceptance in {"accepted", "rejected"}:
            if not any(source.get("kind") in {"user", "document"} for source in approval):
                issue(f"{label}: penerimaan memerlukan bukti user/document")
        elif acceptance != "pending":
            issue(f"{label}: acceptance_status tidak dikenal")

    for row in tables["artifacts.csv"]:
        label = f"artifact {row.get('id')}"
        kind = row.get("kind")
        if kind not in {"diagram", "screenshot", "supporting-document"}:
            issue(f"{label}: kind tidak dikenal")
        require(row, ["caption", "context"], label)
        refs(row, "evidence_ids", label, required=True)
        local_file(row.get("source_path", ""), label + " source")
        rendered = row.get("rendered_path", "")
        if rendered:
            rendered_file = local_file(rendered, label + " rendered")
            extensions = IMAGE_TYPES if kind == "screenshot" else RENDER_TYPES
            if kind in {"diagram", "screenshot"} and rendered_file and rendered_file.suffix.lower() not in extensions:
                issue(f"{label}: ekstensi hasil render tidak sesuai")
        elif kind in {"diagram", "screenshot"}:
            issue(f"{label}: gambar belum tersedia", incomplete=True)

    document = root / "document.md"
    if document.is_file():
        try:
            text = document.read_text(encoding="utf-8")
            prose = re.sub(r"(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$", "", text)
            chapters = re.findall(r"(?mi)^#{1,6}\s+BAB\s+([IVXLCDM]+)\b", prose)
            if chapters != CHAPTERS:
                issue("document.md: BAB I sampai BAB XII harus lengkap dan berurutan (heading Markdown)")
            for target in re.findall(r"!\[[^\]]*\]\(\s*(<[^>]+>|[^)]+)\s*\)", text):
                target = target.strip()
                if target.startswith("<"):
                    target = target[1:target.index(">")]
                elif ' "' in target:
                    target = target.split(' "', 1)[0]
                parsed = urlsplit(target)
                if not parsed.scheme and not parsed.netloc:
                    local_file(unquote(parsed.path), "document.md image")
        except (OSError, UnicodeError) as exc:
            issue(f"document.md: tidak dapat dibaca: {exc}")

    if not tables["coverage.csv"]:
        issue("coverage.csv: belum ada pemetaan bagian template")
    if not tables["uat.csv"]:
        warnings.append("uat.csv: belum ada skenario; periksa kesesuaian cakupan proyek")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--final", action="store_true", help="Perlakukan gap terbuka sebagai error")
    parser.add_argument("--quiet", action="store_true", help="Sembunyikan rincian catatan")
    args = parser.parse_args()
    errors, warnings = validate(args.bundle, final=args.final)
    for message in errors:
        print(f"ERROR: {message}")
    if not args.quiet:
        for message in warnings:
            print(f"CATATAN: {message}")
    print(f"{len(errors)} error, {len(warnings)} catatan. Pemeriksaan konsistensi saja.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
