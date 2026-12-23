# Mulai untuk tim magang

Tujuan awal tim adalah membuat skill menghasilkan dokumentasi yang spesifik terhadap kode dan jujur terhadap bukti yang tersedia.

## Hari pertama

1. Baca README, SKILL.md, dan pemetaan regulasi.
2. Siapkan virtual environment, lalu jalankan `make check`.
3. Jalankan scaffold pada `outputs/latihan` dan lihat berkas yang terbentuk.
4. Baca `examples/sample-project` dan `examples/sample-bundle`. Temukan mana yang berasal dari kode dan mana yang masih memerlukan jawaban pengguna.
5. Jalankan validator pada contoh. Jelaskan mengapa draf dapat konsisten walaupun masih mempunyai catatan.
6. Pilih satu pekerjaan awal pada roadmap dan diskusikan acceptance criteria dengan mentor.

## Pembagian pekerjaan

| Fokus | Hasil yang diharapkan |
|---|---|
| Analisis dan regulasi | Pemetaan pasal, kebutuhan, dan sumber bukti yang dapat direview |
| Diagram | Sumber diagram, renderer lokal, dan pemeriksaan visual |
| UAT dan evidence | Kasus spesifik modul, pengujian validator, ketertelusuran hasil |
| Tooling | Installer, scaffold, packaging, dan CI yang berjalan lintas lokasi |
| Dokumentasi | Onboarding, contoh aman, panduan format dan review |

Satu orang dapat mengambil beberapa fokus sesuai kapasitas. Pembagian peran resmi dan penanggung jawab review ditetapkan mentor.

## Definition of done

- Perubahan menyelesaikan acceptance criteria pada issue.
- Perintah yang relevan sudah dijalankan dan hasilnya dicatat dalam PR.
- Contoh menggunakan data sintetis.
- Tidak ada klaim hasil uji atau kegiatan administratif yang dibuat-buat.
- Referensi dan dokumentasi terdampak sudah diperbarui.
- Mentor menyelesaikan review sebelum merge.

## Latihan pertama

Buat satu kebutuhan dari handler laporan pada proyek contoh, lalu susun skenario input kosong dan akses data pengguna lain. Bedakan kesimpulan dari pembacaan kode dengan hasil tes yang benar-benar dijalankan.

Untuk latihan diagram, mulai dari ERD proyek contoh. Periksa FK, nullability, serta relasi logis terhadap SQL. Jangan memasukkan gambar buatan sebagai screenshot aplikasi.
