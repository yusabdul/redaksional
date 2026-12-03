---
name: daftar-pustaka
description: Susun, rapikan, atau cek daftar pustaka (APA, IEEE, Chicago, Harvard, MLA) tanpa mengarang sumber. Use when diminta daftar pustaka, referensi, sitasi, atau format APA.
metadata:
  version: 1.0.0
  author: yusabdul
  source: https://github.com/yusabdul/redaksional
---

# Daftar pustaka

Daftar pustaka yang keliru membuat naskah ditolak atau dicurigai, sedangkan sumber karangan merupakan pelanggaran akademik. Run selesai jika menghasilkan daftar pustaka final dalam satu gaya yang konsisten, setiap entri lengkap atau ditandai kekurangannya, dan seluruh sitasi dalam teks cocok dengan daftar. Entri yang dilengkapi dengan data tebakan dianggap gagal.

## Pilih mode

- **Tulis**: dari data sumber yang diberikan (judul, penulis, tahun, DOI, URL, atau berkas PDF). Jangan pernah menambahkan sumber yang tidak diberikan user.
- **Poles**: format saja (urutan unsur, tanda baca, huruf miring, kapitalisasi, indentasi gantung).
- **Edit**: format, kelengkapan metadata, serta kecocokan sitasi dalam teks dengan daftar (jika naskah utama disertakan).

Jika mode tidak disebut: daftar + "rapikan/poles" → Poles; naskah atau daftar + "cek/edit/perbaiki" → Edit; data mentah → Tulis.

## Langkah

1. Identifikasi gaya sitasi dan edisinya (misalnya APA edisi ke-7). Jika kampus atau jurnal memiliki panduan selingkung, dahulukan panduan tersebut.
2. Periksa kelengkapan unsur wajib gaya terpilih pada setiap entri. Unsur yang hilang ditandai `[TIDAK ADA: tahun]`, bukan ditebak.
3. Tulis DOI dalam bentuk URL `https://doi.org/...` untuk gaya yang memintanya (seperti APA 7). Jika memiliki akses internet, cocokkan metadata ke DOI; jika tidak, nyatakan bahwa verifikasi DOI belum dilakukan.
4. Urutkan entri sesuai gaya: abjad nama belakang penulis pertama (APA, Harvard, Chicago author-date, MLA) atau urutan kemunculan bernomor (IEEE). Jika menyusun daftar IEEE lepas tanpa teks utama, pertahankan urutan input dan beri catatan penyesuaian nomor.
5. Mode Edit dengan naskah lengkap: buat tabel kecocokan antara sitasi dalam teks dan entri di daftar, lalu laporkan sitasi yatim, entri tak terpakai, serta perbedaan ejaan nama atau tahun. Jika hanya daftar pustaka yang dikirim tanpa naskah utama, lakukan audit format dan kelengkapan metadata saja.

## Aturan genre

- Untuk nama penulis Indonesia tanpa nama keluarga, ikuti panduan selingkung institusi. Jika tidak ada, pakai praktik yang umum di perpustakaan dan jurnal: unsur terakhir nama dijadikan nama belakang (Budi Santoso → `Santoso, B.`). Penulis bernama tunggal ditulis utuh tanpa inisial (`Soekarno. (1965).`). APA 7 sendiri tidak punya aturan khusus nama Indonesia, jadi nyatakan aturan yang dipakai dan terapkan secara konsisten.
- Ikuti aturan kapitalisasi gaya terpilih: APA memakai *sentence case* (huruf besar hanya di awal judul, awal subjudul, dan nama diri) untuk judul artikel dan buku, sedangkan MLA dan Chicago memakai *title case*.
- Pertahankan judul asli sumber berbahasa asing tanpa menerjemahkannya kecuali gaya selingkung memintanya.
- Terapkan satu gaya secara konsisten untuk seluruh daftar.

## Bahasa

- Ikuti EYD Edisi V dan KBBI untuk keterangan pendamping berbahasa Indonesia (seperti "hlm.", "ed.", atau "Diakses pada").
- Gunakan satu format konsisten untuk seluruh entri.

## Output

1. Daftar pustaka final yang siap ditempel (sebutkan catatan indentasi gantung jika format tampilan tidak mendukungnya).
2. Untuk Edit dengan naskah utama: tabel kecocokan sitasi dalam teks dan daftar.
3. Daftar entri yang ditandai `[TIDAK ADA: ...]` atau `[CEK: ...]` (jika ada).

## Jangan

- Mengarang DOI, halaman, volume, nomor, penerbit, atau sumber baru.
- Mencampur dua gaya sitasi dalam satu daftar.
