# SPBE Docs Kit

Skill Codex untuk menyusun dokumentasi SPBE 12 bab dari kode dan bukti proyek, termasuk tujuh tahap SDLC, ERD, UML, screenshot, dan skenario UAT.

## Instalasi

Siapkan Codex, Git, dan Python 3.10 atau lebih baru. Jalankan sekali untuk memasang skill bagi semua proyek yang kamu buka di Codex.

```sh
git clone https://github.com/rizkyrhakiki/spbe-docs-kit.git
cd spbe-docs-kit
python3 scripts/install_skill.py --copy --dest "$HOME/.agents/skills"
```

Di Windows PowerShell, gunakan `python` atau `py -3` sebagai pengganti `python3`. Jika skill belum muncul setelah instalasi, mulai ulang Codex. Lihat [lokasi skill yang dibaca Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

## Cara pakai per proyek

1. Buka **folder proyek aplikasi yang ingin didokumentasikan** di aplikasi Codex atau IDE. Jika memakai Codex CLI, pindah ke folder proyek terlebih dahulu.

   ```sh
   cd "/path/ke/proyek-aplikasi"
   codex
   ```

2. Di sesi Codex pada folder tersebut, kirim prompt ini.

   > Gunakan $generate-spbe-docs untuk membaca proyek ini dan menyusun dokumentasi SPBE 12 bab. Buat ERD dan UML dari kode, ambil screenshot jika aplikasi bisa dijalankan, susun skenario UAT, dan tanyakan informasi yang belum tersedia.

3. Jawab pertanyaan proyek yang muncul dan tinjau drafnya. Secara default, dokumen Markdown dan lampirannya disimpan di `docs/spbe/<nama-proyek>/` dalam proyek aplikasi. Jika ingin lokasi atau format lain, sebutkan di prompt.

Folder `spbe-docs-kit` digunakan saat instalasi. Untuk mendokumentasikan aplikasi lain, buka folder aplikasi itu di Codex dan panggil skill yang sama.

### Instalasi hanya untuk satu proyek

Jika skill perlu tersedia hanya di satu repo, jalankan perintah berikut dari folder `spbe-docs-kit`, lalu buka repo aplikasi tersebut di Codex.

```sh
python3 scripts/install_skill.py --copy --dest "/path/ke/proyek-aplikasi/.agents/skills"
```

Pilih salah satu cara instalasi. Installer menjaga salinan yang sudah ada di tujuan.

## Referensi dan pengembangan

- [Contoh proyek dan dokumen](examples/README.md)
- [Pemetaan tujuh tahap SDLC ke BAB III–IX](skills/generate-spbe-docs/references/regulatory-map.md)
- [Panduan pengembangan](docs/ONBOARDING.md), [kontribusi](CONTRIBUTING.md), dan [roadmap](docs/ROADMAP.md)
- [Asal materi dan status lisensi](NOTICE.md)
