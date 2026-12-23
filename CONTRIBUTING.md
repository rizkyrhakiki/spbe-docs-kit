# Kontribusi

Gunakan satu issue dan satu branch untuk satu perubahan yang dapat direview. Contoh nama branch: `feat/render-local`, `fix/uat-evidence`, atau `docs/onboarding`.

## Persiapan

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
make check
```

Jika Make tidak tersedia, jalankan dari root repository:

```sh
python scripts/check_repository.py
python -m unittest discover -s tests -v
```

Python 3.10 adalah versi minimum yang didukung. Tes tidak boleh bergantung pada lokasi checkout, akun pengguna, layanan cloud, atau data aplikasi produksi.

## Cara mengerjakan

1. Baca issue dan tetapkan perilaku yang diharapkan, contoh input, serta cara membuktikan hasilnya.
2. Buat perubahan terkecil yang menyelesaikan masalah.
3. Jika mengubah kode, tambahkan atau sesuaikan tes untuk perilaku yang berubah.
4. Jika mengubah instruksi skill, lakukan evaluasi dengan proyek sintetis dan catat bagaimana agen merespons bukti yang kurang.
5. Perbarui referensi dan contoh yang terdampak.
6. Jalankan pemeriksaan lokal lalu buat pull request. Sertakan hasil tes dan contoh keluaran yang aman dibagikan.
7. Mentor/maintainer meninjau perubahan sebelum merge.

Perubahan prosa tidak membutuhkan tes yang sekadar mencocokkan kalimat. Perubahan validator, installer, scaffold, atau packaging memerlukan tes perilaku yang relevan.

## Bagian yang sering berubah bersama

| Perubahan | Berkas yang diperiksa |
|---|---|
| Struktur bab | Template aset, template-map, sumber template, scaffold, contoh bundle |
| Kolom/status CSV | Validator, bundle-format, scaffold, fixture dan tes |
| UAT | uat.md, validator, skenario contoh dan tes |
| Regulasi | regulatory-map, sumber resmi, narasi template terkait |
| Integrasi output | SKILL.md, referensi format, README dan roadmap |
| Versi paket | VERSION dan CHANGELOG.md |

## Pemeriksaan paket

```sh
make package
```

ZIP skill ada di `dist/` dan hanya memuat berkas yang dibutuhkan saat skill dipasang. Jangan mengirim isi `.venv`, hasil dokumentasi proyek nyata, atau cache.

## Lisensi dan review

Pemilik proyek belum menetapkan lisensi distribusi. Perubahan lisensi merupakan keputusan maintainer. Sertakan sumber materi yang ditambahkan; jangan menyalin skill pihak lain tanpa memeriksa lisensinya.
