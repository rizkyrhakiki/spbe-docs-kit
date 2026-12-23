# Peta template dan pengisian

Baca bersama `template-source.md` yang memuat teks, tabel, dan petunjuk sumber
yang telah diadaptasi. Pertahankan seluruh subjudul sumber, termasuk bagian yang belum
dapat diisi; beri status dan alasan. Jangan mengganti format ini dengan enam bab
dari generate-tech-docs lama. Penutup telah disetujui menjadi BAB XII.

## Bagian awal

- Sampul: judul lengkap sumber, nama aplikasi, logo instansi yang benar, pemerintah
  daerah, OPD, tahun. Konfirmasi identitas; jangan menganggap semua proyek milik
  instansi yang sama hanya karena sebuah contoh template memakai identitas tertentu.
- Identitas dokumen: nama dokumen/aplikasi/singkatan, jenis aplikasi, status
  pembangunan/pengembangan, OPD, pemilik proses bisnis, pelaksana, tahun, nomor,
  versi, tanggal, dan status dokumen. Singkatan boleh sama dengan nama aplikasi
  bila pengguna menyatakan tidak ada singkatan.
- Lembar pengesahan: diajukan, diperiksa, disetujui; jabatan, nama, NIP, tempat,
  tanggal. Biarkan kolom tanda tangan kosong hingga ada bukti pengesahan.

## BAB I. PENDAHULUAN

Subbagian: Latar Belakang; Dasar Hukum; Maksud dan Tujuan (Maksud, Tujuan);
Ruang Lingkup; Identitas Aplikasi; Pemangku Kepentingan; Sasaran Pengguna.

Sumber teknis: manifest, lockfile, fitur, role, dan integrasi aktual. Sumber
organisasi: Context yang terkonfirmasi, dokumen pengguna, wawancara. Masalah
sebelum aplikasi dan dampak bisnis perlu konfirmasi; fitur tidak membuktikan
riwayat masalah. Tabel stakeholder menyesuaikan pihak yang benar-benar terlibat.

## BAB II. PERSYARATAN TEKNIS APLIKASI SPBE

Subbagian: Persyaratan Umum; Tabel Pemenuhan Persyaratan Umum; Pemanfaatan
Infrastruktur SPBE; Tabel Pemanfaatan Infrastruktur; Persyaratan Data dan
Informasi; Persyaratan Interoperabilitas Data; Persyaratan Keberlangsungan Layanan.

Pertahankan 12 baris persyaratan umum sumber. Setiap status memiliki bukti atau
catatan belum diverifikasi. Bukti administratif perlu diminta. Repo tersimpan
tidak membuktikan pendaftaran/aset/audit; Dockerfile tidak membuktikan hosting
produksi. Tabel infrastruktur mencakup 11 komponen sumber, dengan nilai
Digunakan/Tidak Digunakan/Tidak Diketahui sesuai bukti. Konfirmasi produksi,
backup, retensi, pemilik data, dan prosedur pemulihan.

## BAB III. ANALISIS KEBUTUHAN

Subbagian: Dasar Hukum dan Kewenangan; Permasalahan dan Kebutuhan; Pihak Terkait;
Maksud dan Tujuan Pemanfaatan; Ruang Lingkup Aplikasi; Analisis Biaya dan Manfaat;
Analisis Resiko; Target Waktu Kesiapan Penerapan; Sasaran Pengguna; Lokasi
Implementasi. Pertahankan ejaan judul dari template kecuali pengguna meminta
penyuntingan judul.

Isi kebutuhan yang dapat direkonstruksi dari kode sebagai kebutuhan yang
diidentifikasi dari implementasi, bukan bukti perencanaan historis. Bedakan
risiko usulan dan register risiko yang disahkan. Konfirmasi biaya, manfaat
terukur, skala risiko, PIC, target waktu, dan lokasi.

Tabel: biaya/manfaat; risiko; kelompok pengguna/peran/kebutuhan akses.

## BAB IV. PERENCANAAN

Subbagian: Ruang Lingkup; Proses Bisnis dan Layanan Terkait; Kerangka
Kerja/Framework/Metodologi Software Development; Pelaksana Pembangunan dan
Pengembangan; Peran dan Tanggung Jawab; Jadwal dan Periode Pelaksanaan; Rencana
Aksi; Persyaratan Keamanan Informasi; Sumber Daya (Sumber Daya Manusia, Anggaran,
Sarana Pendukung); Indikator Keberhasilan; Mekanisme Alih Pengetahuan dan
Teknologi; Mekanisme Pemantauan dan Pelaporan; Skalabilitas dan Performa;
Modularitas Aplikasi; Kode Sumber Terbuka; Komponen Umum Aplikasi; Arsitektur
Layanan.

Tabel: pihak/peran/tanggung jawab; jadwal; aksi/waktu/PIC/output; kebutuhan SDM;
indikator/target/metode/bukti. Jadwal dan target hanya diisi dari sumber atau
usulan yang dilabeli dan dimintakan keputusan. Pisahkan rencana dari realisasi.
Jangan menyebut Scrum tanpa jawaban pengguna yang spesifik.

## BAB V. RANCANG BANGUN APLIKASI

Subbagian: Gambaran Umum Arsitektur; Arsitektur Aplikasi; Arsitektur Infrastruktur;
Arsitektur Data; Arsitektur Integrasi; Pemodelan Arsitektur dan Desain; Proses
Bisnis dan Alur Proses; Use Case Diagram; Activity Diagram; Sequence Diagram;
Class Diagram; Entity Relationship Diagram/ERD; Pemetaan Fungsi dan Basis Data;
Hak Akses dan Peran Pengguna; Antarmuka dan Navigasi; Rancangan Pengendalian
Internal (Validasi, Otorisasi, Pencatatan Aktivitas); Rancangan Integrasi dengan
Aplikasi Lain; Rancangan API.

Gunakan diagram yang sesuai untuk setiap sudut pandang. Rujuk diagram yang sama
bila memang mencakup dua subbagian; jangan mengulang gambar tanpa tujuan.
Tabel fungsi/data/CRUD berasal dari handler dan query, hak akses dari server,
kontrak API dari route sampai response. Bedakan route halaman dari API yang
memang dikonsumsi sistem lain. Tidak adanya integrasi harus dijelaskan dengan
lingkup pemeriksaan dan konfirmasi yang tepat.

Untuk proyek fungsional tanpa kelas aplikasi yang bermakna, pertahankan bagian
Class Diagram dan jelaskan struktur modul; tawarkan model konseptual berlabel
jika berguna. Jangan mengarang kelas yang seolah ada dalam source code.

## BAB VI. IMPLEMENTASI

Subbagian: Penerjemahan Rancangan ke Kode Program; Implementasi Basis Data;
Implementasi Aplikasi; Implementasi Infrastruktur; Implementasi API dan
Interoperabilitas; Pengendalian Mutu; Instalasi; Konfigurasi; Dokumentasi
Pengembangan; Alih Pengetahuan dan Teknologi (Sosialisasi, Bimbingan Teknis,
Pelatihan, Konsultasi, Fasilitasi, Pendampingan sesuai kegiatan); Serah Terima
Pekerjaan [Jika Pihak Ketiga].

Sertakan bukti struktur/kode yang relevan, schema yang benar-benar diperiksa,
screenshot aplikasi, dan konfigurasi yang sudah disamarkan. Bukti database
berjalan harus dibedakan dari ERD hasil migrasi. Tabel API aktual menyesuaikan
endpoint yang ditemukan. Kegiatan pelatihan/serah terima perlu sumber kegiatan.
Bukti yang melebihi tiga halaman menjadi lampiran dan dirujuk di BAB XI.

## BAB VII. UJI KELAIKAN

Subbagian: Perencanaan Uji Kelaikan; Identifikasi Objek Pengujian; Rancangan
Pengujian; Skenario Pengujian; Pelaksanaan Pengujian; Jenis dan Hasil Pengujian
(Fungsi, Integrasi, Beban, Keamanan); Evaluasi Hasil Pengujian; Kesimpulan Uji
Kelaikan; Rekomendasi; Bukti dan Dokumentasi Pengujian.

Rujuk `uat.md`. Bagian hasil yang belum dilaksanakan berstatus Belum Diuji.
Jangan menyamakan pemeriksaan statis atau keberadaan unit test dengan pengujian
runtime, hasil beban, pentest, atau penerimaan resmi oleh pemilik proses bisnis.

## BAB VIII. PEMELIHARAAN

Subbagian: Kebijakan dan Tujuan Pemeliharaan; Mekanisme Pemeliharaan; Pemeliharaan
Perfective; Adaptive; Corrective; Preventive; Pemantauan dan Pencatatan
Pemeliharaan; Hasil dan Tindak Lanjut Pemeliharaan.

Changelog, issue, commit relevan, serta SOP membantu menjelaskan teknis.
Keberadaan perubahan kode tidak membuktikan insiden operasional, siapa yang
melaksanakannya, atau persetujuan pemeliharaan. Labeli SOP usulan sebagai usulan.

## BAB IX. EVALUASI

Subbagian: Tujuan Evaluasi; Ruang Lingkup Evaluasi; Evaluasi Siklus Pembangunan
dan Pengembangan; Evaluasi Indikator Keberhasilan; Evaluasi Kinerja dan
Pemanfaatan; Evaluasi Risiko; Hasil Evaluasi; Rekomendasi dan Tindak Lanjut;
Pelaporan Evaluasi.

Gunakan pengukuran, analytics, dokumen evaluasi, hasil uji, atau jawaban pengguna.
Jika belum ada, nyatakan belum dilaksanakan/belum tersedia sesuai konfirmasi,
dan susun rencana evaluasi terpisah. Catatan frekuensi pada sumber bukan bukti
jadwal proyek maupun dasar hukum yang telah diverifikasi.

## BAB X. MANAJEMEN PROYEK

Subbagian: Struktur Organisasi Proyek; Peran dan Tanggung Jawab; Pengelolaan
Ruang Lingkup; Jadwal; Sumber Daya; Risiko Proyek; Perubahan; Mutu; Komunikasi dan
Pelaporan; Konfigurasi dan Versi; Pengendalian Dokumen dan Bukti Pekerjaan.

Gunakan struktur tim/SOP yang dikonfirmasi. Riwayat Git dapat menjelaskan versi,
tetapi bukan bukti adanya project manager, rapat rutin, approval, atau kontrak.

## BAB XI. DOKUMENTASI

Pertahankan 16 kategori: persyaratan/kebutuhan; perencanaan; rancang bangun;
teknis aplikasi; teknis basis data; implementasi; panduan instalasi; konfigurasi;
administrator; pengguna; pemecahan masalah; pengujian; pemeliharaan; evaluasi;
daftar repositori dan lokasi penyimpanan; pengendalian dokumentasi.

Gunakan indeks dengan nama dokumen, status, versi/tanggal bila tersedia, lokasi,
dan bagian terkait. Jangan mengklaim panduan tersedia hanya karena masuk daftar.
Tautkan lampiran UAT, diagram, screenshot, register bukti, dan pertanyaan.

## BAB XII. PENUTUP

Subbagian: Kesimpulan; Saran dan Tindak Lanjut. Kesimpulan mencerminkan cakupan,
hasil, dan gap yang terbukti. Jangan mempertahankan kalimat contoh yang memberi
kesan kepatuhan atau keberhasilan menyeluruh tanpa dasar.

## Tabel sumber

Gunakan header dan urutan kolom sumber pada keluaran utama. Kolom tambahan
seperti ID bukti atau catatan boleh ditambahkan jika meningkatkan ketertelusuran
dan tidak merusak format. Bila tabel sumber hanya mengizinkan Terpenuhi/Belum
Terpenuhi namun bukti belum ada, tulis **Belum diverifikasi** beserta alasannya;
jangan membuat keputusan kepatuhan dari ketiadaan bukti. Pertahankan status
asli yang disahkan jika memang ada dan tunjukkan sumbernya.
