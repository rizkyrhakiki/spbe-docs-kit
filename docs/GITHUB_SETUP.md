# Menyiapkan GitHub

Folder ini adalah repository tersendiri. Isi paket dapat diunggah ke repository GitHub baru setelah pemilik menentukan akun/organisasi serta visibilitasnya.

## Upload repository yang sudah mempunyai commit lokal

Buat repository kosong di GitHub. Jangan menambahkan README awal dari GitHub jika akan mendorong riwayat lokal yang sudah disiapkan.

```sh
git remote add origin https://github.com/rizkyrhakiki/spbe-docs-kit.git
git push -u origin main
```

Perintah di atas merupakan panduan; penyusunan paket ini tidak membuat remote atau menerbitkan repository secara otomatis.

## Setelah upload

- Periksa workflow CI pada tab Actions.
- Undang tim magang dengan akses yang dibutuhkan.
- Tetapkan mentor/maintainer untuk review.
- Atur proteksi branch main dan required status check dari job `check` setelah workflow pertama tersedia.
- Buat issue dari roadmap dengan acceptance criteria.
- Tetapkan lisensi distribusi bila repository akan dibagikan untuk penggunaan ulang.

Template issue dan pull request telah tersedia dalam `.github/`. File CODEOWNERS dapat ditambahkan setelah akun mentor ditetapkan.

## Paket skill

Jalankan `make package` untuk membuat ZIP skill di `dist/`. ZIP tersebut memasang satu skill; arsip source repository juga memuat tes dan dokumentasi pengembangan.
