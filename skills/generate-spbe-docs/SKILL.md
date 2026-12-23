---
name: generate-spbe-docs
description: >-
  Susun atau isi dokumentasi pembangunan dan pengembangan aplikasi SPBE dari
  codebase mengikuti template SPBE 12 bab yang disertakan. Gunakan untuk dokumentasi proyek
  lengkap dengan ERD, UML, diagram arsitektur, screenshot aplikasi, UAT, dan
  pertanyaan atas informasi administratif atau bukti yang belum tersedia.
  Tidak ditujukan untuk PRD/FSD singkat tanpa dokumentasi SPBE lengkap.
---

# Dokumentasi SPBE dari proyek

Isi dokumen berdasarkan kode, pengamatan aplikasi, dokumen pendukung, dan jawaban
pengguna. Tulis dalam bahasa Indonesia formal yang wajar dan spesifik terhadap
proyek. Hasilnya harus bisa ditelusuri kembali ke sumbernya.

Path template, skrip, dan referensi relatif terhadap folder yang berisi
`SKILL.md`. Simpan keluaran di proyek aplikasi. Pilih alat baca berkas,
eksekusi, browser, dan ekspor yang tersedia di lingkungan agen.

## Format yang digunakan

Template utama tersedia dalam paket ini:
[template isian](assets/document-template.md), [peta template](references/template-map.md),
dan [petunjuk sumber yang diadaptasi](references/template-source.md).
Pertahankan sampul, identitas, pengesahan, urutan bab, subbagian, dan tabel.
Penutup menggunakan BAB XII. Jika pengguna menyediakan template native atau
revisi lain, template pengguna yang berlaku. Jangan mengubah sumber template
saat membuat dokumentasi suatu proyek.

Baca [pemetaan regulasi](references/regulatory-map.md) untuk tujuh tahap SDLC
Pasal 6 ayat (2) Permenkomdigi Nomor 6 Tahun 2025 dan kaitannya dengan bab.
Verifikasi sumber resmi kembali saat menyusun pernyataan hukum.

## 1. Tentukan proyek dan keluaran, lalu mulai membaca

- Gunakan folder proyek dari permintaan atau konteks aktif. Jika belum jelas,
  tanyakan lokasi proyek; kerjakan pembacaan template sambil menunggu.
- Ikuti instruksi proyek. Baca Context proyek bila tersedia, lalu verifikasi
  terhadap manifest, lockfile, kode, dan konfigurasi yang relevan. Catat commit,
  tanggal pemeriksaan, serta perubahan kerja yang memengaruhi dokumentasi.
- Gunakan format dan lokasi keluaran yang diminta. Jika pengguna meminta
  "isi template" tanpa menentukan format, buat draf Markdown dari template
  paket beserta bundle bukti. Untuk Google Docs, gunakan salinan template
  melalui konektor yang tersedia; `google-drive:google-docs` dapat digunakan
  bila terpasang. Untuk Obsidian, Word, atau PDF, gunakan format yang diminta
  sesuai alat yang tersedia. Simpan bundle secara default di
  `docs/spbe/<nama-proyek>/` kecuali lokasi lain telah ditentukan.
- Jika template daring tidak dapat diakses, gunakan template paket untuk melanjutkan draf
  lokal dan jelaskan keterbatasan pemindahan format. Jangan mengaku telah membuat
  dokumen daring. Tidak perlu membuat dokumen daring jika hanya diminta draf lokal.
- Baca aturan [bukti dan pertanyaan](references/evidence-and-questions.md).
  Tanyakan informasi penting yang hilang setelah pemeriksaan awal; lanjutkan
  bagian yang tidak bergantung pada jawaban. Jangan mewawancarai ulang hal yang
  sudah diberikan pengguna atau tersedia dari sumber yang dapat diperiksa.

## 2. Bangun inventaris faktual proyek

Telusuri manifest dan lockfile, entrypoint, router, controller/handler/service,
validasi, policy/middleware, model/migrasi/schema, view/komponen navigasi, API,
pekerjaan terjadwal/queue, pengujian, instalasi, konfigurasi deployment, CI, dan
dokumentasi yang relevan. Mulai dengan pencarian terarah; perluas sesuai modul.
Jangan berhenti pada README atau struktur folder.

Hasil pemeriksaan menjadi:

- daftar modul, aktor, peran, hak akses aktual, aturan bisnis, dan alur utama;
- skema data, relasi beserta dasar kardinalitas, penggunaan tabel per fungsi;
- endpoint dan kontrak integrasi yang ditelusuri sampai handler;
- arsitektur aplikasi, infrastruktur yang terbukti, dependensi, dan prosedur operasi;
- pemetaan bagian template ke sumber kode, bukti runtime, atau jawaban pengguna.

Periksa pembatasan di server, bukan hanya tampilan menu. Bedakan konfigurasi
lokal, deklarasi deployment, dan kondisi produksi yang benar-benar diamati.
Contoh domain, versi, peran, biaya, atau spesifikasi dari template tidak boleh
terbawa sebagai fakta proyek. Migrasi/schema menjelaskan rancangan; kondisi
database berjalan perlu bukti introspeksi yang tersedia. Catat ketidaksesuaian.
Gunakan `.env.example` untuk nama dan tujuan variabel. Jangan menyalin secret,
token, password, data pribadi, atau isi `.env` ke dokumen maupun log bukti.

## 3. Susun diagram dan bukti antarmuka

Baca [panduan diagram dan screenshot](references/diagrams-and-screenshots.md).
Buat diagram arsitektur, proses bisnis, use case, activity, sequence, class, dan
ERD sesuai template. Untuk setiap diagram, simpan sumber yang bisa diedit,
gambar hasil render, keterangan, cakupan modul, dan referensi buktinya.
Periksa sintaks dan hasil render. Diagram konseptual atau relasi tanpa constraint
database harus dilabeli sesuai bukti; hindari menambahkan komponen yang tidak ada.

Jalankan aplikasi menggunakan prosedur proyek bila memungkinkan. Periksa dahulu
skrip startup dan dependensinya. Gunakan lingkungan lokal/staging dan akun yang
memang diizinkan; hindari proses startup yang melakukan perubahan produksi.
Ambil screenshot halaman/modul dan peran yang relevan. Jika perlu login atau
akses yang belum tersedia, tanyakan cara akses yang aman dan lanjutkan bagian
lain. Catat keterbatasan cakupan. Mockup atau gambar contoh template tidak boleh
menjadi bukti implementasi.

## 4. Rancang UAT dan dokumentasikan pengujian secara jujur

Baca [panduan UAT](references/uat.md). Turunkan skenario dari modul, aturan
bisnis, akses, dan alur kode yang sudah dibaca. Sertakan prasyarat, langkah
konkret, data uji, expected result, acceptance criteria, serta hubungan ke
kebutuhan dan bukti. Buat kasus positif dan kasus penolakan yang relevan.

Menyusun skenario tidak berarti tes telah dijalankan. Isi hasil aktual, tanggal,
pelaksana, dan status lulus/gagal hanya dengan bukti pelaksanaan. Pengujian oleh
agen dicatat sebagai pengujian teknis; penerimaan resmi UAT memerlukan konfirmasi
atau dokumen dari pengguna yang berwenang. Jangan membuat tanda tangan,
persetujuan, berita acara, hasil beban, hasil keamanan, atau skor pengujian.

## 5. Isi seluruh template dan tutup kekurangan informasi

Gunakan peta template untuk mengisi bab dengan fakta yang diperiksa. Untuk
bagian yang belum tersedia, tulis status yang tepat dan pertanyaan/tindak lanjut
yang diperlukan. Perbedaan berikut harus tetap jelas:

- implementasi yang ditemukan dan implementasi yang telah diamati berjalan;
- rencana/usulan, kegiatan yang telah dilakukan, dan hasil yang telah disahkan;
- informasi belum diketahui, persyaratan belum dipenuhi, dan bagian tidak relevan.

Metodologi tidak boleh ditebak dari struktur repo atau riwayat commit. Jika
pengguna menjawab "Agile", tanyakan pendekatannya: Scrum, Kanban, XP, atau kustom.
Nominal anggaran, jabatan resmi, PIC, tenggat, target kinerja, SLA/RTO/RPO,
status pendaftaran/aset, lisensi aplikasi, audit, dan pengesahan perlu sumber
yang sesuai. Baca dependensi lisensi sebagai bukti komponen; jangan menyimpulkan
lisensi aplikasi dari framework yang dipakai.

Pertahankan dasar hukum pada template sebagai referensi yang perlu diperiksa
melalui sumber resmi ketika dipakai. Verifikasi nomor, judul, status, pasal, dan
relevansinya sebelum menyatakan kewajiban atau kepatuhan. Jangan mengarang
pemetaan K1-K75. Referensi ringkasan dari skill lama bukan daftar resmi lengkap.
Klaim kepatuhan membutuhkan bukti; pemeriksaan kode saja bukan hasil audit resmi.

## 6. Sunting dengan humanizer dan prinsip anti-slop

- Jika skill `humanizer` terpasang, gunakan dalam embedded/file mode. Fokuskan
  penyuntingan pada narasi akhir dan pertahankan makna, batas bukti, angka,
  tabel hasil, kode, dan sumber diagram.
- Pengguna meminta anti-slop. Baca `design-taste-frontend` bila tersedia dan
  terapkan bagian yang sesuai: kecocokan dengan audiens, hierarki yang jelas,
  konsistensi, keterbacaan, dan visual yang benar-benar membawa informasi.
  Skill tersebut berfokus pada frontend; jangan memaksakan hero, animasi,
  font pemasaran, kartu, atau aturan landing page ke dokumen pemerintahan.
- Format dokumen tetap mengikuti template, termasuk Times New Roman pada
  keluaran native bila itulah gaya sumber. Humanizer tidak mengubah judul baku,
  struktur bab, istilah resmi, identifier, atau status bukti.
- Hindari kalimat promosi seperti "aman dan optimal" tanpa bukti. Jelaskan
  tindakan dan batasnya secara konkret. Hilangkan narasi generik yang diulang
  pada banyak bab; gunakan rujukan silang.
- Jika skill pendamping tidak tersedia, terapkan panduan penulisan bagian ini
  langsung pada draf.

## 7. Periksa dan serahkan

Pertahankan dokumen utama ringkas per kebutuhan template, tanpa memotong isi
substantif. Bukti/screenshot yang melebihi tiga halaman ditempatkan pada lampiran
terpisah, lalu ditautkan melalui BAB XI. Gunakan
[struktur bundle](references/bundle-format.md) untuk register sumber, pertanyaan,
UAT, serta diagram/screenshot. Pemetaan sumber terperinci boleh tetap di lampiran
agar narasi utama terbaca wajar.

Jalankan skrip dari folder skill, dengan path absolut ke folder bundle di proyek
aplikasi. Gunakan Python 3.10 atau lebih baru.

```sh
python3 scripts/scaffold_bundle.py --name "<nama aplikasi>" --output "<path absolut bundle>"
python3 scripts/validate_bundle.py "<path absolut bundle>"
```

Skrip memeriksa konsistensi dasar, bukan membuktikan isi benar. Untuk penyerahan
final gunakan `--final`; draf dengan pertanyaan terbuka tetap diberi status Draft.
Status Final dokumen tidak otomatis berarti seluruh persyaratan terpenuhi atau
aplikasi telah lulus UAT. Periksa sumber dan temuan secara manual juga.

Untuk Google Docs, gunakan salinan native dan baca ulang semua tab yang diubah,
tabel, gambar, tautan, dan pengesahan. Ganti gambar contoh serta petunjuk isian.
Untuk Word atau PDF, gunakan alat ekspor yang tersedia di lingkungan agen.
Skill `documents:documents` dan `pdf:pdf` dapat dipakai bila terpasang.
Jika alat format tertentu tidak tersedia, selesaikan draf lokal dan laporkan keluaran yang tertunda.
Render dan lihat halaman saat keluaran berhalaman dibuat agar tidak ada diagram
terpotong, tabel melewati margin, teks terlalu kecil, atau referensi rusak.
Sumber diagram saja belum setara dengan diagram yang telah dirender.

Laporkan lokasi/link dokumen dan lampiran, cakupan pemeriksaan/pengujian,
pertanyaan penting yang tersisa, serta batasan akses yang memengaruhi hasil.
Jangan mengubah kode aplikasi untuk memenuhi bagian dokumen yang belum tersedia;
catat gap dan tanyakan keputusan pengguna jika perlu pekerjaan implementasi.
