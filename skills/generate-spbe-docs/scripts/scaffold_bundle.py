#!/usr/bin/env python3
"""Create an unfilled SPBE draft bundle without inventing project facts."""

import argparse
import csv
import re
from datetime import date
from pathlib import Path

from validate_bundle import HEADERS


SKILL_ROOT = Path(__file__).resolve().parents[1]


def section_names(text):
    """Use heading hierarchy so repeated section titles stay unambiguous."""
    stack = {}
    active = False
    for line in text.splitlines():
        match = re.match(r"^(#{2,4})\s+(.+?)\s*$", line)
        if not match:
            continue
        level, name = len(match[1]), match[2]
        if level == 2:
            active = name.startswith("BAB ")
            stack = {2: name} if active else {}
            continue
        if active:
            stack = {key: value for key, value in stack.items() if key < level}
            stack[level] = name
            yield " / ".join(stack[key] for key in sorted(stack))


def scaffold(output, name, document_date=None):
    name = name.strip()
    if not name or any(ord(char) < 32 for char in name):
        raise ValueError("Nama aplikasi harus terisi dan tidak memuat karakter kontrol")
    document_date = document_date or date.today().isoformat()
    date.fromisoformat(document_date)
    output = Path(output).expanduser()
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"Folder tujuan sudah ada: {output}")
    template = (SKILL_ROOT / "assets/document-template.md").read_text(encoding="utf-8")
    document = template.replace("{{APP_NAME}}", name.replace("|", r"\|"))
    document = document.replace("{{DOCUMENT_DATE}}", document_date)
    sections = list(section_names(document))
    output.mkdir(parents=True)
    (output / "document.md").write_text(document, encoding="utf-8")
    context = (
        "# Konteks dokumentasi\n\n"
        f"Nama aplikasi: {name}\nTanggal draf: {document_date}\nStatus: Draft\n\n"
        "- Lokasi proyek: belum ditentukan.\n"
        "- Commit/versi dan perubahan kerja: belum diperiksa.\n"
        "- Lingkungan yang diakses: belum ada.\n"
        "- Keluaran utama: Markdown lokal; format lain mengikuti permintaan pengguna.\n"
        "- Cakupan dan batas akses: harus diisi setelah pemeriksaan.\n\n"
        "Kerangka ini belum memuat hasil analisis, pengujian, screenshot, atau persetujuan.\n"
    )
    (output / "context.md").write_text(context, encoding="utf-8")
    for filename, header in HEADERS.items():
        with (output / filename).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=header.split(","))
            writer.writeheader()
            if filename == "coverage.csv":
                writer.writerows(
                    dict(section=section, status="unknown", evidence_ids="",
                         note="Belum ditelaah; perlu pemeriksaan proyek atau konfirmasi.")
                    for section in sections
                )
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="Nama aplikasi")
    parser.add_argument("--output", type=Path, required=True, help="Folder baru untuk bundle")
    parser.add_argument("--date", help="Tanggal dokumen ISO YYYY-MM-DD")
    args = parser.parse_args()
    try:
        output = scaffold(args.output, args.name, args.date)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")
    print(f"Draf dibuat: {output}")
    print("Isi dari bukti proyek; seluruh subbagian coverage dimulai dengan status unknown.")


if __name__ == "__main__":
    main()
