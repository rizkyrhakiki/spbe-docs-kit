# Panduan pengembangan

Gunakan panduan ini untuk mengubah skill, template, atau alat bantu di SPBE Docs Kit. Untuk memasang dan menjalankan skill pada proyek aplikasi, ikuti [README](../README.md).

## Siapkan lingkungan pengembangan

Clone repository, gunakan Python 3.10 atau lebih baru, lalu buat virtual environment dari root repository.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
make check
```

Di Windows PowerShell, aktifkan dengan `.venv\Scripts\Activate.ps1`. Perintah pengganti Make tersedia di [CONTRIBUTING.md](../CONTRIBUTING.md). GitHub Actions menjalankan pemeriksaan pada Python 3.10 dan 3.13.

## Kenali bagian yang dikerjakan

| Lokasi | Isi |
|---|---|
| `skills/generate-spbe-docs/` | Instruksi agen, format dokumen, referensi SPBE, scaffold, dan validator |
| `scripts/` | Pemeriksa repository, installer, dan pembuat ZIP |
| `tests/` | Pengujian alat bantu dan proyek contoh |
| `examples/` | Proyek dan bundle dokumentasi sintetis |
| `docs/` dan `.github/` | Panduan pengembangan, roadmap, dan CI |

Baca [arsitektur paket](ARCHITECTURE.md) untuk melihat alur data dan batas validator. Diagram, screenshot, dan ekspor dokumen dikerjakan oleh agen memakai alat yang tersedia di lingkungannya.

## Coba dengan data sintetis

```sh
python3 skills/generate-spbe-docs/scripts/scaffold_bundle.py --name "Aplikasi Demo" --output outputs/demo
python3 skills/generate-spbe-docs/scripts/validate_bundle.py outputs/demo --quiet
python3 skills/generate-spbe-docs/scripts/validate_bundle.py examples/sample-bundle --quiet
```

Scaffold menyiapkan draf dan kolom bukti yang akan diisi agen. Mode `--final` menolak bagian dengan informasi yang belum diketahui, pertanyaan terbuka, dan diagram yang belum dirender. Lihat [contoh bundle](../examples/README.md) untuk membandingkan sumber kode, rencana UAT, dan status bukti.

Untuk menguji perubahan pada instruksi skill, coba jalankan skill terhadap proyek sintetis dan bandingkan temuannya dengan kode. Sebagai contoh, ambil aturan judul wajib diisi atau akses laporan berdasarkan kepemilikan, lalu periksa apakah UAT yang dibuat menyebut prasyarat dan hasil yang dapat diamati.

## Kirim perubahan

Pilih pekerjaan dari [roadmap](ROADMAP.md) atau buat issue. Sertakan hasil `make check` dan contoh keluaran yang relevan dalam pull request. Jika paket instalasi berubah, jalankan `make package` dan periksa ZIP di `dist/`. Lihat [alur kontribusi](../CONTRIBUTING.md) dan [pengaturan GitHub untuk pengelola](GITHUB_SETUP.md).
