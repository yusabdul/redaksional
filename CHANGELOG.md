# Changelog

## 1.1.1

- README: daftar agen diperbarui menjadi Claude Code, Codex, Grok Build (dulu Cursor), Antigravity, dan OpenCode, lengkap dengan folder instalasinya. Aplikasi chat dipisah ke tabel sendiri.
- Perbaikan: `templates/SKILL.md` tidak lagi ikut terpasang lewat `npx skills add`. Jumlah skill yang terpasang kini tepat 12.
- Deskripsi di ketiga manifest disesuaikan dengan daftar agen terbaru.
- Thumbnail baru di bagian atas README.

## 1.1.0

- Kategori baru `penyuntingan/` dengan dua skill: `bahasa-bersih` (memanusiakan dan menjernihkan teks) dan `bahasa-teknis` (SOP, manual perakitan, spesifikasi perabot).
- Rujukan ejaan: EYD Edisi V (2022) dan KBBI Daring resmi. PUEBI tidak lagi dirujuk karena sudah tidak berlaku. Gaya selingkung penerbit tetap didahulukan.
- `scripts/cek_gaya.py` pada kedua skill: pemeriksa pola, panjang kalimat, dan `--compare` untuk fidelitas.
- Metode dua tahap dan aturan fidelitas terinspirasi dari ste80-humanizer (Dodaios); tidak ada teks atau daftar kata yang disalin. ASD-STE100 tidak dipakai sebagai standar dan tidak ada klaim kepatuhan.

## 1.0.0

- Rilis awal: 10 skill berita, artikel, dan akademik.
