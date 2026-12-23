# SPBE Docs Kit

Agent Skill untuk menyusun dokumentasi SPBE 12 bab dari kode dan bukti proyek, termasuk tujuh tahap SDLC, ERD, UML, screenshot, dan skenario UAT.

## Instalasi langsung dari GitHub

Buka terminal di **root proyek aplikasi** yang ingin didokumentasikan. Siapkan Git dan Node.js 22.20 atau lebih baru untuk installer, serta Python 3.10 atau lebih baru untuk membuat kerangka dokumen dan menjalankan validator.

```sh
npx skills add rizkyrhakiki/spbe-docs-kit --skill generate-spbe-docs --agent claude-code antigravity codex cursor github-copilot opencode --copy --yes
```

Perintah ini memasang skill di proyek aktif. Jika hanya memakai satu harness, isi `--agent` dengan satu ID pada tabel di bawah. Tambahkan `--global` jika skill perlu tersedia untuk semua proyek di akun pengguna lokal. [Panduan opsi instalasi](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#options)

| Harness | ID `--agent` | Cara memanggil di sesi proyek |
| --- | --- | --- |
| Claude Code | `claude-code` | `/generate-spbe-docs` · [Panduan Claude Code](https://code.claude.com/docs/en/skills) |
| Google Antigravity | `antigravity` | `/generate-spbe-docs` · [Panduan Antigravity](https://antigravity.google/docs/skills/) |
| Codex | `codex` | `$generate-spbe-docs` · [Panduan Codex](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | `cursor` | Pilih `generate-spbe-docs` dari menu `/` di Agent Chat · [Panduan Cursor](https://cursor.com/changelog/2-4#skills) |
| GitHub Copilot | `github-copilot` | Minta Copilot memakai skill `generate-spbe-docs` dalam prompt Agent mode · [Panduan Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) |
| OpenCode | `opencode` | Minta agen memuat skill `generate-spbe-docs` · [Panduan OpenCode](https://opencode.ai/docs/skills/) |

Pada instalasi proyek, Claude Code membaca salinan dari `.claude/skills/`. Target lainnya memakai `.agents/skills/`. Jika skill belum muncul, buka kembali folder proyek atau mulai sesi baru. [Lokasi Agent Skills per harness](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

### Opsi bawaan Codex

Di Codex, kirim prompt ini untuk memasang skill bagi semua proyek di komputer.

```text
Gunakan $skill-installer untuk memasang skill dari
https://github.com/rizkyrhakiki/spbe-docs-kit/tree/main/skills/generate-spbe-docs
Pakai metode Git (--method git) dan pasang ke folder skill pengguna ~/.agents/skills.
```

### Instalasi manual lewat Git dan Python

Clone repo kit lalu arahkan installer ke folder skill di proyek aplikasi. Gunakan `.claude/skills` untuk Claude Code atau `.agents/skills` untuk target lain pada tabel.

```sh
git clone https://github.com/rizkyrhakiki/spbe-docs-kit.git
cd spbe-docs-kit
python3 scripts/install_skill.py --copy --dest "/path/ke/proyek-aplikasi/.agents/skills"
```

Di Windows PowerShell, gunakan `python` atau `py -3` sebagai pengganti `python3`.

### Claude di web

Dari repo kit yang sudah di-clone, jalankan `python3 scripts/package_skill.py` dan unggah ZIP yang dihasilkan di `dist/` melalui menu **Skills** di Claude. Berikan Claude akses atau lampirkan berkas proyek yang boleh dibaca. [Panduan unggah skill ke Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Cara pakai per proyek

1. Buka folder proyek aplikasi di harness yang kamu pakai.
2. Panggil skill sesuai tabel atau kirim prompt berikut.

   > Gunakan skill generate-spbe-docs untuk membaca proyek ini dan menyusun dokumentasi SPBE 12 bab. Buat ERD dan UML dari kode, ambil screenshot jika aplikasi bisa dijalankan, susun skenario UAT, dan tanyakan informasi yang belum tersedia.

3. Jawab pertanyaan proyek dan tinjau hasilnya. Untuk proyek lokal, draf Markdown dan lampiran disimpan di `docs/spbe/<nama-proyek>/` pada proyek aplikasi secara default.

Screenshot langsung membutuhkan akses ke aplikasi yang berjalan dan alat browser. Ekspor Google Docs, Word, dan PDF mengikuti alat yang tersedia di harness. Draf Markdown dan sumber diagram tetap bisa disiapkan saat ekspor atau pengambilan screenshot tertunda.

## Referensi dan pengembangan

- [Contoh proyek dan dokumen](examples/README.md)
- [Pemetaan tujuh tahap SDLC ke BAB III–IX](skills/generate-spbe-docs/references/regulatory-map.md)
- [Panduan pengembangan](docs/ONBOARDING.md), [kontribusi](CONTRIBUTING.md), dan [roadmap](docs/ROADMAP.md)
- [Asal materi dan status lisensi](NOTICE.md)
