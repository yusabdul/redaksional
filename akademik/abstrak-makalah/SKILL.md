---
name: abstrak-makalah
description: Tulis, poles, atau edit abstrak makalah, skripsi, atau jurnal (Indonesia/Inggris) dengan hasil berangka dan kata kunci. Use when diminta abstrak, abstract, atau kata kunci makalah.
metadata:
  version: 1.0.0
  author: yusabdul
  source: https://github.com/yusabdul/redaksional
---

# Abstrak makalah

Abstrak dibaca untuk memutuskan apakah makalah layak dibaca penuh. Isinya berdiri sendiri dan hanya memuat temuan yang ada di naskah. Run selesai jika menghasilkan abstrak final yang sesuai batas kata, memuat hasil utama dengan angka, dan diikuti kata kunci. Abstrak yang hanya berisi rencana ("penelitian ini akan membahas") tanpa hasil dianggap gagal.

## Pilih mode

- **Tulis**: dari naskah lengkap atau bagian pendahuluan, metode, hasil, dan simpulan. Jika hasil belum tersedia, minta dulu. Jangan mengarang angka atau temuan.
- **Poles**: bahasa saja. Isi, angka, dan urutan tetap.
- **Edit**: kelengkapan unsur, kesesuaian dengan naskah, dan panjang kata.

Jika mode tidak disebut: draf + "rapikan/poles" → Poles; draf + "edit/perbaiki/cek/tinjau" → Edit; draf tanpa perintah eksplisit → Edit; tanpa draf → Tulis.

## Langkah

1. Baca ketentuan batas kata, bahasa (Indonesia, Inggris, atau keduanya), jumlah kata kunci, dan format (satu paragraf atau terstruktur) dari prompt atau panduan jurnal. Jika tidak disebutkan, langsung gunakan standar default (1 paragraf, 150–250 kata, 3–5 kata kunci) dan nyatakan asumsi tersebut di akhir.
2. Susun unsur berurutan: latar dan masalah (1–2 kalimat), tujuan (1 kalimat), metode (desain, sampel, alat analisis), hasil utama dengan angka, serta simpulan dan implikasi.
3. Cocokkan setiap angka dan klaim dengan isi naskah. Data atau angka yang tidak ditemukan ditandai `[CEK: ...]`.
4. Pilih kata kunci yang tidak sekadar mengulang judul, lalu urutkan sesuai ketentuan jurnal (abjad atau tingkat kepentingan).
5. Untuk versi dua bahasa: pastikan kedua versi memuat isi dan angka yang sama dengan padanan istilah teknis yang baku di bidangnya.

## Aturan genre

- Tanpa kutipan pustaka, singkatan yang tidak dijelaskan, tabel, atau gambar.
- Abstrak bahasa Inggris memakai kala lampau (*past tense*) untuk metode dan hasil, serta kala kini (*present tense*) untuk simpulan yang berlaku umum.
- Hanya memuat klaim yang terbukti di naskah.
- Tulis hasil secara konkret ("meningkat 23%"), bukan "menunjukkan hasil yang signifikan" tanpa angka.

## Bahasa

- Bahasa Indonesia mengikuti EYD Edisi V dan KBBI, dengan padanan istilah yang baku di bidang ilmunya.
- Hindari frasa pengisi ("Dewasa ini", "Seiring perkembangan zaman", "Penelitian ini sangat penting").

## Output

1. Abstrak final (dan versi bahasa lain jika diminta) beserta jumlah kata.
2. Kata kunci.
3. Untuk Poles atau Edit: daftar perubahan singkat.
4. Daftar `[CEK: ...]` (jika ada).

## Jangan

- Menambahkan temuan, angka, atau simpulan yang tidak ada di naskah.
- Melebihi batas kata yang ditentukan.
