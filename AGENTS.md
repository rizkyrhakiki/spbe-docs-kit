# Instruksi pengembangan SPBE Docs Kit

Repository ini mengembangkan skill, template, dan alat bantu dokumentasi SPBE. Skill yang dipasang berada di `skills/generate-spbe-docs/`. Baca `docs/ARCHITECTURE.md` dan `CONTRIBUTING.md` untuk memahami batas komponennya.

- Pertahankan tujuh tahap SDLC dan struktur 12 bab. Jika ada perubahan regulasi, gunakan sumber resmi dan perbarui pemetaan beserta penjelasannya.
- Pisahkan status belum diketahui, belum dipenuhi, usulan, dan tidak relevan.
- Hasil UAT pass/fail memerlukan bukti pelaksanaan; penerimaan resmi memiliki sumber tersendiri.
- Pengujian dan contoh repository memakai data sintetis serta temporary directory.
- Jangan memasukkan data proyek nyata, secret, screenshot internal, path pengguna, atau tautan dokumen privat ke fixture dan contoh.
- Perubahan bundle schema harus memperbarui validator, scaffold, referensi, contoh, dan tes yang terdampak.
- Detail diagram, UAT, dan format khusus ditempatkan pada referensinya; jaga SKILL.md mudah dibaca.
- Alat baru harus punya kegunaan yang jelas. Hindari menambah server, UI, atau framework hanya untuk mengemas skill.
- Sebelum menyerahkan perubahan, jalankan `make check`. Untuk perubahan paket, jalankan `make package` dan periksa isi ZIP.
- Laporkan apa yang diuji serta keterbatasan yang masih ada. Jangan menyatakan workflow daring atau pilot aplikasi berhasil tanpa pelaksanaan.
