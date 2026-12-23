# Bundle dokumentasi

Gunakan bundle lokal untuk bukti, meskipun dokumen utama berupa Google Docs.
Bundle disimpan di lokasi yang ditentukan pengguna atau `docs/spbe/<proyek>/`.

```text
<bundle>/
  document.md          Isi utama yang selaras dengan template
  context.md           Snapshot proyek, lingkungan, format/tautan utama, batas akses
  evidence.csv         Register sumber
  coverage.csv         Pemetaan bagian template ke bukti/status
  questions.csv        Pertanyaan dan keputusan pengguna
  uat.csv              Skenario, hasil teknis, dan status penerimaan
  artifacts.csv        Indeks diagram, screenshot, dan lampiran
  diagrams/            Sumber diagram dan hasil render
  screenshots/         Capture nyata yang dipilih
  attachments/         Bukti, catatan tes, UAT panjang, dan panduan bila diperlukan
```

Folder aset hanya dibuat bila digunakan. File Word/PDF dan tautan Google Docs
ditambahkan sesuai keluaran yang diminta. `document.md` adalah salinan isi utama
untuk pemeriksaan konsistensi, bukan pengganti fidelity format native. Untuk
dokumen lama yang hanya diedit sebagian, pertahankan cakupan permintaan;
validator ini ditujukan pada pembuatan bundle lengkap, bukan alasan menulis ulang.

Gunakan CSV UTF-8 dengan header berikut, urutan bebas. Sel yang memuat koma atau
baris baru dikutip menurut aturan CSV. Daftar ID bukti dipisahkan titik koma.

```csv
id,kind,source,locator,summary,observed_at
```

`evidence.csv`: kind = code/runtime/document/user/executed-test. Source berupa
path kode relatif terhadap proyek pada context, path bukti relatif bundle, atau
tautan sumber. Locator menunjuk simbol/range/halaman/kasus. Jangan menyalin
kredensial; observed_at memakai ISO date atau datetime yang sebenarnya.

```csv
section,status,evidence_ids,note
```

`coverage.csv`: satu baris tiap subbagian substantif, bukan hanya per bab.
Section menggunakan judul/subjudul atau nomor yang mudah dicocokkan. Status
verified/derived/unknown/not-met/not-applicable/proposed. Verified dan derived
memerlukan evidence_ids. Status lain memerlukan note yang menjelaskan kondisi.

```csv
id,sections,question,answer,status,evidence_ids
```

`questions.csv`: status open/answered/deferred. Answered memerlukan jawaban dan
bukti user/document. Deferred memerlukan alasan penundaan yang benar-benar
diberikan pengguna. Jika tidak ada pertanyaan, cukup header, tanpa baris rekaan.

```csv
id,requirement_id,module,role,preconditions,test_data,steps,expected_result,acceptance_criteria,actual_result,status,tested_at,tested_by,environment,evidence_ids,acceptance_status,acceptance_evidence_ids
```

`uat.csv`: status dan penerimaan mengikuti `uat.md`. Test data harus sintetis
atau aman. Tetap kosongkan metadata pelaksanaan untuk kasus not-run. Referensi
kebutuhan harus konsisten dengan inventaris dalam document/attachments.

```csv
id,kind,source_path,rendered_path,caption,context,evidence_ids
```

`artifacts.csv`: kind = diagram/screenshot/supporting-document. Path relatif
bundle dan file benar-benar ada. Diagram memerlukan source_path yang bisa diedit
dan rendered_path SVG/PNG/PDF. Screenshot memakai source_path capture aktual dan
rendered_path gambar yang dipakai (boleh sama). Context berisi cakupan dan
metadata, misalnya route/role/environment/tanggal/viewport. Semua artifact
memerlukan evidence_ids dan caption. Lampiran pendukung boleh tanpa rendered_path.

## Pemeriksaan

```sh
python3 <folder-skill>/scripts/validate_bundle.py <bundle>
python3 <folder-skill>/scripts/validate_bundle.py <bundle> --final
```

Pemeriksa menolak ID duplikat, referensi bukti yang tidak ada, hasil tes tanpa
catatan pelaksanaan, penerimaan tanpa sumber, file artifact yang hilang, link
gambar lokal yang rusak, dan bab tidak lengkap/berurutan. Mode final juga menolak
pertanyaan terbuka, informasi unknown, skenario terhalang, atau diagram belum
dirender. Kasus not-run tetap boleh bila dokumen jelas menyatakan belum diuji;
status Final dokumen tidak berarti aplikasi lulus pengujian.

Pemeriksa tidak menilai kebenaran hukum, keaslian screenshot, makna diagram,
kelengkapan seluruh modul, atau kualitas prosa. Semua itu perlu review agen.
Jangan mengubah status agar lolos skrip; perbaiki bukti atau serahkan sebagai draf
dengan gap yang dinyatakan.
