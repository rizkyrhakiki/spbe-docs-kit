# Bukti dan pertanyaan yang belum terjawab

## Ketertelusuran

Catat snapshot proyek: lokasi, branch/commit bila ada, waktu pemeriksaan, perubahan
kerja relevan, dan lingkungan yang benar-benar diakses. Jangan menganggap kode
di repo sama dengan deployment produksi tanpa bukti versi deployment.

Gunakan ID bukti stabil, misalnya E-001. Setiap klaim penting pada matriks
`coverage.csv` merujuk satu atau lebih bukti. Rujukan kode mencakup path, simbol
atau rentang yang relevan, serta snapshot; jawaban pengguna mencakup tanggal dan
pokok jawabannya. Ringkasan bukti tetap bebas secret.

| Kind | Makna | Batas penggunaan |
|---|---|---|
| code | Manifest, migrasi, route, handler, konfigurasi | Membuktikan deklarasi/perilaku kode, belum tentu produksi |
| runtime | Pengamatan UI, respons, schema database yang diakses | Hanya untuk lingkungan, peran, dan waktu yang diamati |
| document | SOP, kontrak, keputusan, laporan, dokumen resmi | Klaim mengikuti isi, versi, dan cakupan sumber |
| user | Jawaban atau keputusan pengguna | Jangan memperluas jawaban ke fakta lain |
| executed-test | Log/catatan pelaksanaan tes dengan hasil aktual | Rujuk kasus, lingkungan, tanggal, pelaksana, dan hasil |

Jika sumber bertentangan, catat perbedaannya dan minta keputusan yang diperlukan.
Utamakan bukti yang langsung mendukung klaim. Jangan menyembunyikan drift antara
Context, migrasi, dan runtime dengan memilih salah satu tanpa penjelasan.

## Status bagian dokumen

- `verified`: ada bukti langsung yang cukup untuk klaim tersebut.
- `derived`: disusun dari implementasi; misalnya kebutuhan hasil rekonstruksi.
- `unknown`: informasi atau bukti belum tersedia, perlu konfirmasi.
- `not-met`: persyaratan belum dipenuhi menurut pemeriksaan/konfirmasi yang sesuai.
- `not-applicable`: tidak relevan, dengan alasan dan sumber keputusan.
- `proposed`: usulan rencana/target/SOP, bukan kegiatan yang sudah dilaksanakan.

Dalam prosa gunakan padanan Indonesia. Kode status digunakan pada CSV saja.
`unknown` tidak sama dengan `not-met`. File yang tidak ditemukan pada pencarian
awal juga tidak otomatis tidak ada di seluruh organisasi.

## Bertanya sambil bekerja

1. Periksa sumber proyek dan dokumen terkait terlebih dahulu.
2. Kelompokkan gap menurut dampaknya pada bab, keputusan, dan bukti.
3. Tanyakan satu sampai tiga pertanyaan ringkas dalam satu giliran. Satukan
   pertanyaan administratif yang berkaitan; hindari daftar formulir sangat panjang.
4. Sebutkan apa yang sudah ditemukan, apa yang belum diketahui, dan bab yang
   membutuhkan jawabannya. Tawarkan jawaban Tidak tahu/Belum ada jika masuk akal.
5. Bila alat pertanyaan asinkron tersedia, gunakan untuk melanjutkan analisis
   independen. Jika tidak, tanyakan lewat percakapan biasa dan jelaskan pekerjaan
   yang bisa dilanjutkan. Jawaban yang belum datang tetap berstatus terbuka.
6. Rekam jawaban sekali dan gunakan konsisten di seluruh bagian. Ajukan pertanyaan
   lanjutan hanya jika jawabannya memang belum menyelesaikan gap.

Contoh yang tepat setelah membaca proyek:

> Aku menemukan aplikasi web dengan tiga peran di middleware. Untuk identitas
> dokumen dan BAB IV, siapa OPD pemilik serta pelaksana resminya, dan pengembangan
> ini menggunakan metodologi apa? Jika Agile, sebutkan Scrum, Kanban, XP, atau
> pendekatan kustom.

Contoh pertanyaan tahap berikutnya sesuai temuan:

- BAB II: lingkungan produksi dikelola siapa, bukti pendaftaran/aset/audit ada
  di mana, dan bagaimana backup/pemulihan benar-benar dijalankan?
- BAB III/IV: apakah ada anggaran, jadwal, PIC, dan target kinerja yang telah
  ditetapkan? Jika belum, apakah dibutuhkan usulan terpisah?
- BAB VI/VII: kegiatan alih pengetahuan dan UAT sudah dilaksanakan atau baru
  direncanakan? Mana catatan hasil dan pihak penerimanya?
- BAB VIII/IX/X: apakah SOP pemeliharaan, laporan evaluasi, dan struktur tim
  tersedia? Jika tidak, catat status atau tawarkan rancangan berlabel usulan.

Jangan meminta seluruh daftar ini di awal tanpa melihat kebutuhan proyek.

## Jika kebutuhan dokumen tidak ditemukan dalam aplikasi

Jelaskan perbedaannya: fitur tidak ditemukan, bukti belum tersedia, atau bagian
tidak berlaku. Minta keputusan bila berpengaruh pada ruang lingkup, status
persyaratan, atau penyerahan. Pengisian dokumen tidak memberi izin untuk
menambahkan fitur, menjalankan migrasi produksi, membuat data resmi, atau
menetapkan kebijakan organisasi.

## Kepatuhan dan angka

Verifikasi sumber regulasi melalui JDIH penerbit atau sumber pemerintah resmi
ketika membuat pernyataan hukum. Simpan URL, judul, nomor/tahun, pasal/lampiran,
tanggal pemeriksaan, dan kaitannya dengan bagian dokumen. Jika tidak dapat
diverifikasi, tulis status referensinya; jangan menyatakan telah patuh.

Jangan menggunakan nomor K1-K75 dari ringkasan lama sebagai daftar resmi.
Gunakan kriteria resmi yang tersedia, atau dokumentasikan kontrol yang ditemukan
dengan nama kategorinya dan nyatakan batas cakupan. Hasil pemeriksaan teknis
bukan sertifikasi atau persetujuan audit.

Angka aktual memerlukan pengukuran/sumber. Target, perkiraan biaya, risk rating,
dan indikator yang disusun agen diberi label usulan dan dasar perhitungannya;
jangan memasukkannya sebagai hasil historis atau kebijakan yang sudah berlaku.
