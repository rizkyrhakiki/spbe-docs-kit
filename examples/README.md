# Contoh sintetis

`sample-project/` adalah layanan laporan kecil berbasis SQLite untuk latihan membaca kode. Ini bukan aplikasi produksi dan tidak mempunyai UI browser atau autentikasi lengkap.

`sample-bundle/` adalah draf dokumentasi contoh. Diagramnya masih berupa sumber yang belum dirender. UAT berstatus not-run; tidak ada hasil atau penerimaan resmi yang disimulasikan sebagai kegiatan nyata.

Jalankan:

```sh
python3 skills/generate-spbe-docs/scripts/validate_bundle.py examples/sample-bundle --quiet
```

Draf dapat lolos konsistensi dengan catatan. Mode final akan menolak informasi unknown, pertanyaan terbuka, dan diagram yang belum dirender. Tambahkan bukti hanya setelah pemeriksaan atau pelaksanaan yang benar-benar dilakukan.
