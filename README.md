# SPBE Docs Kit

Skill AI untuk menyusun dokumentasi pembangunan dan pengembangan aplikasi SPBE dari codebase, bukti aplikasi, dan konfirmasi pengguna.

Repository: [rizkyrhakiki/spbe-docs-kit](https://github.com/rizkyrhakiki/spbe-docs-kit). Nama skill yang dipanggil: `$generate-spbe-docs`. Versi awal: **0.1.0**.

## Yang tersedia

- Alur pemeriksaan modul, role, route, handler, schema, API, dan konfigurasi proyek.
- Template 12 bab, termasuk tujuh tahap SDLC dari analisis kebutuhan sampai evaluasi.
- Panduan ERD, UML, arsitektur, diagram proses, dan screenshot aplikasi.
- Skenario UAT dengan pemisahan hasil teknis dan penerimaan resmi.
- Register sumber, pemetaan bukti, dan pertanyaan untuk informasi yang belum tersedia.
- Penyuntingan dengan humanizer dan prinsip anti-slop, dengan fallback bila skill pendamping tidak terpasang.
- Pembuat kerangka bundle, validator konsistensi, installer lokal, pengujian otomatis, dan workflow GitHub Actions.

Paket ini berisi instruksi untuk agen serta alat bantu Python. Pembacaan proyek, render diagram, interaksi browser, dan ekspor dokumen dilakukan oleh agen dengan alat yang tersedia di lingkungannya. Belum tersedia satu perintah yang menjalankan seluruh proses tanpa agen.

## Dasar format

Tujuh tahap SDLC dipetakan ke BAB III sampai BAB IX berdasarkan Pasal 6 ayat (2) Peraturan Menteri Komunikasi dan Digital Nomor 6 Tahun 2025. Penjelasan dan sumber resminya tersedia dalam [pemetaan regulasi](skills/generate-spbe-docs/references/regulatory-map.md).

Template bawaan sudah tersedia lokal. Tidak diperlukan akses ke Obsidian atau dokumen Google Docs pribadi. Identitas instansi, pejabat, anggaran, jadwal, dan hasil pengujian harus berasal dari bukti proyek.

## Mulai untuk pengembang

Persyaratan: Python **3.10 atau lebih baru** dan Git. Validator dan scaffold menggunakan standard library Python. Pemeriksa repository memakai PyYAML sebagai dependency pengembangan.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
make check
```

Di Windows, aktifkan virtual environment melalui `.venv\Scripts\Activate.ps1`. Perintah Python yang setara dengan Make tersedia dalam [CONTRIBUTING.md](CONTRIBUTING.md).

## Pasang skill

Dari folder repository:

```sh
python3 scripts/install_skill.py
```

Installer membuat symlink ke skill di `$CODEX_HOME/skills`, atau `~/.codex/skills` bila variabel tersebut tidak ditetapkan. Repository harus tetap tersedia selama symlink digunakan. Untuk salinan mandiri atau lokasi lain:

```sh
python3 scripts/install_skill.py --copy --dest ./local-skills
```

Installer menolak menimpa skill yang sudah ada. Jika sebelumnya terpasang versi dari Obsidian, pilih satu instalasi aktif dan pindahkan versi lama melalui keputusan maintainer. Instalasi ulang terhadap symlink yang sudah menunjuk sumber yang sama aman dilakukan.

Panggil skill dari sesi agen:

> Gunakan $generate-spbe-docs untuk membaca proyek ini dan membuat dokumentasi SPBE 12 bab. Buat diagram, ambil screenshot bila aplikasinya dapat dijalankan, susun UAT, dan tanyakan informasi yang belum tersedia.

## Coba alat bantu tanpa layanan eksternal

```sh
python3 skills/generate-spbe-docs/scripts/scaffold_bundle.py --name "Aplikasi Demo" --output outputs/demo
python3 skills/generate-spbe-docs/scripts/validate_bundle.py outputs/demo --quiet
```

Scaffold membuat draf kosong berstatus belum diketahui; agen tetap harus membaca proyek dan mengisinya. Mode `--final` menolak gap terbuka sesuai aturan validator. Kelulusan validator adalah pemeriksaan konsistensi berkas, bukan penilaian kepatuhan atau bukti bahwa aplikasi sudah lulus UAT.

Contoh proyek dan bundle sintetis tersedia dalam [examples](examples/README.md).

## Struktur repository

```text
skills/generate-spbe-docs/   Skill yang dapat dipasang
  SKILL.md
  agents/openai.yaml
  assets/                  Template isian
  references/              Regulasi, pemetaan bab, diagram, bukti, UAT
  scripts/                 Scaffold dan validator bundle
scripts/                   Pemeriksa repo, installer, pembuat ZIP skill
tests/                     Pengujian perilaku alat bantu
examples/                  Proyek dan bundle sintetis
docs/                      Arsitektur, onboarding, roadmap, penyiapan GitHub
.github/                   CI serta template issue dan pull request
```

Mulai kontribusi melalui [panduan tim magang](docs/ONBOARDING.md), [roadmap](docs/ROADMAP.md), dan [CONTRIBUTING.md](CONTRIBUTING.md).

## Status pengembangan

Versi ini merupakan baseline skill dan alat bantu yang dapat diuji secara lokal. Belum ada pilot end-to-end terhadap proyek produksi dalam repository ini. Renderer diagram, otomasi screenshot, dan konektor Google Docs/Word/PDF mengikuti ketersediaan lingkungan agen; integrasi khususnya tercatat dalam roadmap.

CI disiapkan untuk Python 3.10 dan 3.13. Hasil CI daring baru tersedia setelah repository diunggah dan workflow berjalan. Lihat [panduan GitHub](docs/GITHUB_SETUP.md) untuk upload dan penyiapan tim.

## Distribusi

Lisensi distribusi belum ditetapkan oleh pemilik proyek. Jangan memberi label MIT/Apache atau menyatakan seluruh materi bebas digunakan sebelum maintainer menetapkan lisensi. Asal materi dan batas paket dijelaskan dalam [NOTICE.md](NOTICE.md).
