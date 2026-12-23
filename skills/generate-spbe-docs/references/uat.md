# Skenario UAT dan hasil uji kelaikan

## Bentuk skenario dari implementasi

Bangun daftar kebutuhan/modul dengan ID stabil. Untuk setiap alur penting,
telusuri route, middleware/policy, validasi, handler/service, penyimpanan, dan
keluaran. Terjemahkan menjadi tindakan yang dapat dilakukan pengguna.

Skenario menyesuaikan proyek, misalnya:

- login/logout, sesi habis, dan penolakan kredensial;
- akses tiap peran, penolakan fitur, dan kepemilikan data lintas pengguna;
- CRUD, pencarian/filter, pagination, serta state kosong;
- field wajib, format/rentang, duplikasi, dan perubahan status bisnis;
- upload/download, tipe dan ukuran file, akses terhadap file;
- laporan/ekspor dan kesesuaian data;
- integrasi berhasil/gagal, timeout, antrean, dan konsistensi bila ada.

Tidak semua contoh harus ada. Jika modul di luar daftar ditemukan, buat skenario
yang relevan. Coverage dihitung terhadap inventaris aktual, bukan kuota kasus.

## Kolom tabel

Pada dokumen utama, pertahankan tabel UAT dengan:
ID Skenario; Fitur/Modul; Peran; Prasyarat/Data Uji; Langkah Pengujian;
Ekspektasi Hasil; Kriteria Penerimaan. Tambahkan Hasil Aktual, Status, Bukti,
Tanggal/Pelaksana bila ada pelaksanaan. Rujuk lampiran untuk tabel yang panjang.

CSV pendamping mengikuti schema pada `bundle-format.md`. Langkah menyebut
tindakan konkret dan urut. Expected result menjelaskan perilaku teramati dan
perubahan data yang relevan. Hindari kriteria seperti "sesuai harapan" atau
"berjalan baik". Target waktu atau beban hanya dicantumkan jika ada dasar.

## Status pelaksanaan dan penerimaan

| Status uji | Kapan digunakan |
|---|---|
| not-run | Skenario disusun, belum dieksekusi |
| pass | Ada pelaksanaan dan hasil aktual memenuhi kriteria |
| fail | Ada pelaksanaan dan hasil aktual tidak memenuhi kriteria |
| blocked | Tes tak dapat dijalankan; jelaskan penghalang |
| not-applicable | Tidak relevan dengan alasan yang terdokumentasi |

Penerimaan resmi dicatat terpisah: `pending`, `accepted`, atau `rejected`.
Status uji teknis pass tidak otomatis berarti accepted. Persetujuan memerlukan
konfirmasi pihak berwenang atau dokumen penerimaan; agen bukan penandatangan.

Untuk pass/fail, catat tanggal, pelaksana, lingkungan/versi, hasil aktual, dan
bukti `executed-test`. Catatan tes terstruktur dapat menjadi bukti bila mencatat
langkah serta hasil yang benar-benar diamati. Jangan memakai screenshot menu
umum atau pembacaan kode sebagai bukti bahwa kasus tertentu dieksekusi.

## Batas pengujian

Menulis dokumentasi mengizinkan pemeriksaan baca dan penyusunan skenario.
Pengujian yang mengubah data menggunakan lingkungan uji terisolasi dan data
yang diizinkan. Jangan mengirim notifikasi nyata, melakukan pembayaran, atau
menguji beban/serangan pada produksi tanpa izin spesifik. Jika lingkungan tidak
tersedia, selesaikan rencana dan jelaskan hasil uji yang masih diperlukan.

Jalankan perintah test yang sesuai jika aman dan dibutuhkan; bedakan suite unit,
integrasi, browser, beban, keamanan, dan UAT pengguna. Catat hasil perintah serta
batas cakupannya. Tes yang sudah ada tetapi tidak dijalankan berstatus belum
diverifikasi; file test bukan hasil tes.

## BAB VII

Pisahkan rencana, pelaksanaan, hasil fungsi/integrasi/beban/keamanan, evaluasi,
kesimpulan, rekomendasi, dan bukti. Jangan menyatakan aplikasi laik menyeluruh
jika hanya beberapa modul diuji. Gunakan kesimpulan dengan lingkup yang tepat,
misalnya: "Pengujian teknis mencakup login dan unggah laporan pada staging.
Pengujian beban serta penerimaan oleh pemilik proses bisnis belum dilaksanakan."

Dalam rekap, bedakan lulus, gagal, belum diuji, terhalang, dan tidak relevan.
Jika menampilkan persentase, jelaskan penyebutnya; jangan menyembunyikan skenario
belum diuji dengan menghitung hanya kasus yang sudah lulus.
