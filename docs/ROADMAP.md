# Roadmap tim

## Baseline yang tersedia

- [x] Skill dan referensi SPBE 12 bab.
- [x] Pemetaan tujuh tahap SDLC ke bab dokumen.
- [x] Scaffold, validator bundle, installer, dan packaging.
- [x] Contoh sintetis dan pengujian lokal.
- [x] Workflow CI dan template kontribusi.
- [ ] Eksekusi CI pada repository GitHub yang sudah diunggah.
- [ ] Pilot dokumentasi proyek lengkap dengan review pemilik proses bisnis.

## Pekerjaan awal yang dapat menjadi issue

### P0-01: Pilot proyek sintetis lengkap

Hasil: bundle dari sample-project yang direview mentor, daftar pertanyaan, diagram yang dirender, dan catatan batas cakupan. Tidak ada penerimaan resmi UAT yang direka.

Selesai ketika setiap bagian template mempunyai isi atau status yang dapat dijelaskan, serta sumbernya dapat ditemukan kembali.

### P0-02: Periksa cakupan subbagian template

Hasil: pemeriksaan yang mendeteksi subbagian wajib belum memiliki coverage. Validator sekarang memeriksa bab dan konsistensi dasar; kelengkapan makna per subbagian masih perlu review.

Selesai ketika fixture kehilangan satu subbagian ditolak dengan pesan yang jelas tanpa merusak kemampuan menulis draf.

### P0-03: Pilihan lisensi dan pengelola repository

Keputusan maintainer: lisensi distribusi, visibilitas repo, mentor reviewer, dan aturan branch. Setelah identitas tim tersedia, tambahkan CODEOWNERS jika diperlukan.

## Integrasi berikutnya

### P1-01: Renderer diagram lokal

Buat adapter Mermaid/PlantUML dengan deteksi tool, versi, timeout, dan keluaran SVG/PNG. Selesai ketika contoh valid dirender, sintaks salah dilaporkan, dan schema tidak dikirim ke layanan publik.

### P1-02: Screenshot aplikasi uji

Buat alur browser untuk halaman/peran yang dikonfigurasi. Selesai ketika capture mencatat route, role, waktu, viewport, dan error akses; tidak mengarang halaman yang gagal dibuka.

### P1-03: Ekspor Word/PDF

Buat jalur ekspor template yang mempertahankan heading, tabel, caption, dan lampiran. Selesai setelah hasil dirender dan diperiksa secara visual, termasuk tabel panjang dan ERD lebar.

### P1-04: Google Docs native

Gunakan salinan template yang disediakan pengguna, ganti isian/gambar contoh, dan verifikasi readback. Tidak memerlukan dokumen privat yang ditanam di source code.

### P1-05: Regresi lintas stack

Tambahkan fixture kecil untuk stack yang benar-benar digunakan tim, misalnya Laravel dan Node. Selesai ketika kebutuhan, hak akses, dan ERD berasal dari fixture masing-masing.

## Arah lanjutan

- Migrasi schema bundle bila format berubah.
- Manifest kebutuhan dan pelacakan kebutuhan ke test case yang lebih terstruktur.
- Review visual lintas format dan pengelolaan lampiran.
- Pilot proyek nyata dengan izin serta data yang sesuai, setelah alur sintetis stabil.
