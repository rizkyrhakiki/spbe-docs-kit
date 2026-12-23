# Diagram, UML, ERD, dan screenshot aplikasi

## Pilih representasi yang sesuai

| Keluaran | Sumber yang harus diperiksa | Representasi |
|---|---|---|
| Gambaran arsitektur | Entrypoint, deployment, layanan, penyimpanan, integrasi | Mermaid flowchart/C4 atau Graphviz, dengan batas sistem |
| Infrastruktur | Konfigurasi dan bukti lingkungan yang diakses | Diagram deployment, label fakta dan rencana terpisah |
| Alur bisnis | Handler/service, validasi, status dan keputusan | Flowchart dengan percabangan yang nyata |
| Use case UML | Aktor, hak akses server, fungsi | PlantUML use case atau Mermaid use case yang didukung renderer |
| Activity UML | Urutan tindakan, keputusan, pelaksana | PlantUML activity dengan awal/akhir dan swimlane bila berguna |
| Sequence | UI, handler, service, DB, integrasi, respons gagal | Mermaid sequenceDiagram atau PlantUML sequence |
| Class | Kelas/model/type dan dependensi yang nyata | Mermaid classDiagram atau PlantUML class |
| ERD | Migrasi/schema/model, introspeksi DB jika tersedia | Mermaid erDiagram atau PlantUML ER |

Gunakan toolchain atau skill diagram yang tersedia. Skill Figma/FigJam hanya
perlu dimuat jika pengguna memilih keluaran Figma/FigJam; bukan prasyarat membuat
diagram lokal. Jangan bergantung pada plugin yang tidak tersedia.

Periksa kemampuan versi renderer. Dokumentasi Mermaid saat pemeriksaan sumber
menyediakan `usecase-beta`; versi/host yang lebih lama mungkin belum mendukungnya.
Gunakan sintaks resmi yang kompatibel atau PlantUML. Flowchart beraktor dan aksi
elips adalah **representasi use case**, bukan otomatis UML formal. Jika renderer
UML tidak tersedia, simpan sumber PlantUML dengan status render tertunda, atau
gunakan representasi flowchart berlabel dengan persetujuan pengguna. Bedakan
juga activity UML dari flowchart biasa.

## Kebenaran model

- Setiap node, relasi, actor, operasi, dan constraint harus punya sumber.
- ERD memuat PK/FK, atribut penting, kardinalitas, dan opsionalitas yang benar.
  `user_id` saja tidak membuktikan FK, indeks unik, cascade, atau kepemilikan.
  Nyatakan relasi logis tanpa constraint sebagai relasi logis. Periksa nullable,
  unique, tabel penghubung, dan relasi polymorphic bila relevan.
- Class diagram mengikuti kelas/type yang ada. Untuk pendekatan fungsional,
  jelaskan ketidakrelevanan atau tampilkan model konseptual yang diberi label.
- Sequence memasukkan otorisasi, validasi, efek samping dan kegagalan penting
  yang ditemukan. Jangan menggambar transaksi atomic atau retry jika tidak ada.
- Arsitektur tidak boleh menambahkan WAF, autoscaling, cloud, cache, queue,
  backup site, atau integrasi yang belum terbukti. Rencana ditampilkan terpisah.
- Pecah ERD/diagram besar per modul, disertai overview hubungan lintas modul.
  Satu gambar yang tak terbaca bukan pemenuhan bagian diagram.

## Render dan periksa

Simpan `.mmd`, `.puml`, atau sumber native lain di `diagrams/`, dengan nama
deskriptif stabil. Render lokal memakai renderer yang tersedia setelah memeriksa
versi dan bantuannya. Contoh toolchain: Mermaid CLI, PlantUML, atau Graphviz.
Periksa sintaks melalui renderer; keberhasilan menulis file belum cukup.

Simpan SVG untuk diagram yang perlu diperbesar dan PNG yang terbaca untuk
penyisipan ke dokumen yang membutuhkannya. Periksa gambar hasil render secara
visual: teks, arah panah, legend, cardinality, overlap, dan ukuran pada halaman.
Jangan mengunggah schema internal ke renderer publik untuk mengatasi ketiadaan
renderer lokal. Bila dependency tidak tersedia, gunakan mekanisme instalasi
yang diizinkan atau catat blocker dan serahkan sumber sebagai pekerjaan belum
dirender. Jangan menyatakan tahap visual selesai dalam kondisi itu.

Sumber utama sintaks jika perlu verifikasi:
https://mermaid.js.org/syntax/entityRelationshipDiagram.html
https://mermaid.js.org/syntax/sequenceDiagram.html
https://mermaid.js.org/syntax/classDiagram.html
https://mermaid.js.org/syntax/usecase.html
https://plantuml.com/use-case-diagram
https://plantuml.com/activity-diagram-beta

## Pengambilan screenshot

1. Baca cara menjalankan proyek, startup script, dependensi, dan konfigurasi.
   Utamakan instance lokal/staging yang sudah tersedia. Jangan memakai seed,
   migrasi, atau akun bawaan ke produksi agar tampilan terlihat terisi.
2. Gunakan browser bawaan agen, browser terhubung, atau alat screenshot lokal
   yang tersedia. Jika akses browser tidak tersedia, catat halaman dan peran
   yang masih membutuhkan bukti.
3. Buat matriks halaman dan peran dari route serta navigasi: login, beranda per
   peran, daftar/detail, formulir, laporan, pengaturan, dan integrasi relevan.
   Untuk fitur dengan tampilan identik boleh satu contoh representatif, disertai
   daftar cakupan dan alasan. Jangan mengklaim semua halaman telah dicapture.
4. Gunakan akun uji yang diizinkan. Mintalah login aman jika perlu; jangan meminta
   password ditulis ke dokumen. Data dummy hanya pada lingkungan uji yang memang
   diizinkan dan harus diberi label. Navigasi bukti cukup dilakukan secara baca;
   tindakan submit mengikuti izin pengujian dan lingkungan yang digunakan.
5. Ambil screenshot setelah loading stabil, tanpa dev overlay atau toast yang
   menutupi isi. Gunakan ukuran viewport konsisten; dokumentasikan ukuran yang
   dipakai. Tambahkan tampilan mobile bila relevan pada platform/cakupan proyek.
6. Simpan gambar dan metadata: ID, modul/halaman, path tanpa token/query sensitif,
   role, lingkungan, tanggal, viewport, serta bagian dokumen yang didukung.
   Redaksi data sensitif bila perlu dengan metode yang diizinkan. Jika belum
   bisa menyamarkan, gunakan akun/data uji atau jangan masukkan gambar tersebut.
7. Periksa gambar aktual. Untuk database atau konfigurasi, screenshot hanya
   diambil jika alat dan akses tersedia; output teks schema/konfigurasi yang
   disamarkan dapat menjadi bukti terpisah, bukan screenshot rekaan.

Screenshot membuktikan tampilan yang diamati. Screenshot menu tidak membuktikan
otorisasi backend, keberhasilan CRUD, keamanan, atau penerimaan UAT.

## Lampiran dan penyisipan

Tambahkan caption dan ID gambar yang dirujuk narasi. Gambar contoh pada template
harus diganti atau dihapus jika tidak relevan. Logo instansi juga perlu benar.
Masukkan gambar penting di BAB V/VI, lalu pindahkan bukti berjumlah besar ke
lampiran terpisah sesuai aturan tiga halaman dan indeks BAB XI.

Jika native Google Docs membutuhkan gambar pada URI yang dapat diakses,
gunakan mekanisme connector yang tersedia dan sharing sesuai izin pengguna.
Jangan membuka akses publik demi penyisipan. Jika penyisipan belum dapat
dilakukan, sediakan lampiran lokal beserta catatan bahwa dokumen daring belum
lengkap; jangan mengganti screenshot dengan placeholder tanpa penjelasan.
