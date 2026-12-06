# Menambah skill

1. Pilih folder kategori: `berita/`, `artikel/`, `akademik/`, atau `penyuntingan/`. Kategori baru juga harus ditambahkan ke array `skills` di `.claude-plugin/plugin.json` dan `.cursor-plugin/plugin.json`.
2. Salin `templates/SKILL.md` ke `<kategori>/<nama-skill>/SKILL.md`.
3. Isi `name` sama persis dengan nama folder (huruf kecil, tanda hubung, maksimal 64 karakter), lalu perbarui `metadata.source` ke URL repositori.
4. Tulis `description` maksimal 200 karakter (batas Claude.ai): apa hasilnya, lalu "Use when ..." dengan kata kunci yang benar-benar diketik pengguna. Agen memilih skill hanya dari kalimat ini.
5. Contoh panjang atau tabel referensi taruh di file `.md` terpisah di folder yang sama (misalnya `references/`), lalu tautkan dari `SKILL.md`. Usahakan `SKILL.md` di bawah 300 baris.
6. Tambahkan satu baris di tabel kategori yang sesuai di `README.md`.
7. Perbarui jumlah skill dan naikkan `version` di ketiga manifest.
8. Jalankan `node scripts/validate-skills.mjs` dan perbaiki setiap `FAIL`.

## Aturan menulis skill

- Setiap skill memuat tiga mode: Tulis, Poles, Edit, dengan batas yang jelas tentang apa yang boleh diubah.
- Setiap skill berakhir pada naskah final, daftar perubahan (untuk Poles dan Edit), serta daftar `[TIDAK ADA: ...]` atau `[CEK: ...]` jika ada. Sebutkan secara tegas kondisi run yang selesai dan yang dianggap gagal.
- Skill tidak boleh menyuruh agen mengarang fakta, kutipan, angka, atau sumber.
- Setiap skill harus bisa berdiri sendiri karena bisa dipasang satu per satu. Jangan merujuk file di luar folder skill.
- Bagian `Jangan` memuat larangan yang paling sering dilanggar di genre tersebut.

## Versi

- Per skill: `metadata.version` di frontmatter, dinaikkan saat perilaku skill berubah.
- Repo: `version` di ketiga manifest, harus sama. Patch untuk perbaikan, minor untuk skill baru, major untuk skill yang diganti nama atau dihapus.
