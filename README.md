# SPBE Docs Kit

Skill Codex untuk menyusun dokumentasi SPBE 12 bab dari kode dan bukti proyek, termasuk tujuh tahap SDLC, ERD, UML, screenshot, dan skenario UAT.

## Instalasi langsung dari GitHub

Buka Codex dan kirim prompt berikut. Codex mengambil folder skill dari GitHub dan memasangnya untuk semua proyek yang kamu buka.

```text
Gunakan $skill-installer untuk memasang skill dari
https://github.com/rizkyrhakiki/spbe-docs-kit/tree/main/skills/generate-spbe-docs
Pakai metode Git (--method git) dan pasang ke folder skill pengguna ~/.agents/skills.
```

Siapkan Git dan Python 3.10 atau lebih baru untuk menjalankan installer dan alat bantu dokumen. Jika skill belum muncul setelah instalasi, mulai ulang Codex. [Panduan instalasi skill Codex](https://learn.chatgpt.com/docs/build-skills#install-curated-skills-for-local-use)

### Instalasi lewat terminal

Clone repo dan jalankan installer dari folder `spbe-docs-kit`.

```sh
git clone https://github.com/rizkyrhakiki/spbe-docs-kit.git
cd spbe-docs-kit
python3 scripts/install_skill.py --copy --dest "$HOME/.agents/skills"
```

Di Windows PowerShell, gunakan `python` atau `py -3` sebagai pengganti `python3`.

## Cara pakai per proyek

1. Buka **folder proyek aplikasi yang ingin didokumentasikan** di aplikasi Codex atau IDE. Jika memakai Codex CLI, pindah ke folder proyek terlebih dahulu.

   ```sh
   cd "/path/ke/proyek-aplikasi"
   codex
   ```

2. Di sesi Codex pada folder tersebut, kirim prompt ini.

   > Gunakan $generate-spbe-docs untuk membaca proyek ini dan menyusun dokumentasi SPBE 12 bab. Buat ERD dan UML dari kode, ambil screenshot jika aplikasi bisa dijalankan, susun skenario UAT, dan tanyakan informasi yang belum tersedia.

3. Jawab pertanyaan proyek yang muncul dan tinjau drafnya. Secara default, dokumen Markdown dan lampirannya disimpan di `docs/spbe/<nama-proyek>/` dalam proyek aplikasi. Jika ingin lokasi atau format lain, sebutkan di prompt.

Untuk mendokumentasikan aplikasi lain, buka folder aplikasi itu di Codex dan panggil skill yang sama.

### Instalasi hanya untuk satu proyek

Untuk membatasi skill ke satu repo, buka folder aplikasi di Codex lalu gunakan prompt instalasi GitHub dengan tujuan `.agents/skills` di root repo aplikasi. [Lokasi skill per proyek di Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

Jika memakai terminal, jalankan perintah berikut dari folder `spbe-docs-kit`.

```sh
python3 scripts/install_skill.py --copy --dest "/path/ke/proyek-aplikasi/.agents/skills"
```

Pilih salah satu cara instalasi. Installer menjaga salinan yang sudah ada di tujuan.

## Referensi dan pengembangan

- [Contoh proyek dan dokumen](examples/README.md)
- [Pemetaan tujuh tahap SDLC ke BAB III–IX](skills/generate-spbe-docs/references/regulatory-map.md)
- [Panduan pengembangan](docs/ONBOARDING.md), [kontribusi](CONTRIBUTING.md), dan [roadmap](docs/ROADMAP.md)
- [Asal materi dan status lisensi](NOTICE.md)
