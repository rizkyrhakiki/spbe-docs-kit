# Arsitektur paket

SPBE Docs Kit terdiri atas instruksi agen, format bundle, dan alat bantu lokal. Tidak ada server aplikasi atau layanan model di dalam paket.

## Alur penggunaan

```mermaid
flowchart LR
    P[Proyek dan dokumen pendukung] --> A[Agen membaca skill]
    A --> I[Inventaris modul dan sumber]
    I --> Q[Konfirmasi informasi yang hilang]
    I --> D[Diagram dan bukti aplikasi]
    Q --> B[Bundle dokumentasi]
    D --> B
    B --> V[Validator konsistensi]
    V --> R[Review isi dan visual]
    R --> O[Dokumen dan lampiran]
```

Mermaid dalam dokumen ini menjelaskan alur toolkit. Diagram aplikasi yang didokumentasikan harus diturunkan dari proyek aktual.

## Komponen

| Komponen | Tanggung jawab |
|---|---|
| SKILL.md | Memilih alur kerja, menjaga ruang lingkup, mengarahkan penggunaan referensi |
| assets/document-template.md | Struktur dokumen yang dapat diisi |
| references | Peta regulasi/bab, aturan bukti, diagram, screenshot, dan UAT |
| scaffold_bundle.py | Menyiapkan template serta header CSV dengan status awal unknown |
| validate_bundle.py | Memeriksa referensi, status, metadata hasil tes, dan keberadaan artifact |
| check_repository.py | Memeriksa frontmatter, referensi paket, syntax Python, dan portabilitas |
| install_skill.py | Menautkan atau menyalin paket ke lokasi skill pengguna |
| package_skill.py | Menghasilkan ZIP skill tanpa cache dan berkas pengembangan |

Scaffold dan validator berbagi schema melalui konstanta HEADERS pada validator. Perubahan schema perlu mempertimbangkan bundle lama; tulis petunjuk migrasi jika format berubah.

## Batas validasi

Validator tidak membuktikan screenshot asli, isi diagram benar, semua modul tercakup, suatu pihak berwenang memberi persetujuan, atau aplikasi memenuhi regulasi. Agen dan reviewer tetap memeriksa sumber, cakupan, serta hasil render.

Mode final berhubungan dengan penutupan gap dokumen. Skenario belum dijalankan tetap dapat dicatat secara jujur. Status final dokumen tidak mengubah status pengujian aplikasi.

## Integrasi lingkungan

Browser/screenshot, renderer Mermaid/PlantUML, serta Google Docs/Word/PDF merupakan kemampuan lingkungan agen. Ketiadaan alat harus menghasilkan draf atau bagian tertunda yang dinyatakan jelas. Instalasi paket ini tidak otomatis memasang semua alat tersebut.
