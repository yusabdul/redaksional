---
name: berita-bencana
description: Tulis, poles, atau edit berita bencana alam dengan data korban dari BNPB/BPBD/BMKG beserta jam datanya. Use when diminta berita bencana, gempa, banjir, longsor, atau erupsi.
metadata:
  version: 1.0.0
  author: yusabdul
  source: https://github.com/yusabdul/redaksional
---

# Berita bencana alam

Berita bencana dibaca oleh warga terdampak dan keluarga korban yang membutuhkan kepastian informasi. Prioritasnya adalah akurasi, kejelasan data, dan petunjuk keselamatan yang bisa langsung ditindaklanjuti. Run selesai jika menghasilkan naskah final yang setiap angkanya mencantumkan sumber resmi serta jam pembaruan data. Angka korban tanpa sumber dan jam pembaruan dianggap gagal.

## Pilih mode

- **Tulis**: dari bahan mentah (rilis BNPB atau BPBD, laporan lapangan, keterangan resmi). Jika bahan belum ada, minta dulu. Jangan mengarang angka korban, nama lokasi, atau kutipan.
- **Poles**: bahasa saja. Fakta, angka, dan urutan tetap.
- **Edit**: struktur, kelengkapan data, akurasi, dan panjang naskah. Tandai setiap angka yang belum bersumber.

Jika mode tidak disebut: draf + "rapikan/poles" → Poles; draf + "edit/perbaiki/cek" → Edit; tanpa draf → Tulis.

## Langkah

1. Kumpulkan data wajib: jenis bencana, lokasi lengkap (desa, kecamatan, kabupaten/kota, provinsi), waktu kejadian, jumlah korban (meninggal, hilang, luka, mengungsi), dampak kerusakan, dan status tanggap darurat.
2. Cantumkan sumber resmi dan jam pembaruan (sesuai zona waktu lokasi: WIB, WITA, atau WIT) pada setiap angka ("Hingga pukul 14.00 WITA, BPBD mencatat..."). Jika dua lembaga merilis angka berbeda, tampilkan keduanya beserta sumber masing-masing tanpa merata-ratakannya.
3. Rujuk sumber utama sesuai bidangnya: BNPB dan BPBD (korban dan dampak), BMKG (gempa, tsunami, cuaca ekstrem), PVMBG (aktivitas gunung api), dan Basarnas (pencarian dan pertolongan). Sumber di luar lembaga tersebut ditandai `[CEK: ...]`.
4. Susun lead yang memuat jenis bencana, lokasi, waktu kejadian, dan dampak terbesar yang sudah terkonfirmasi.
5. Bangun tubuh berita dari kronologi singkat, langkah penanganan, kebutuhan mendesak pengungsi, hingga informasi layanan publik (lokasi posko, nomor darurat resmi, akses jalan yang ditutup, dan peringatan lanjutan).

## Aturan genre

- Tulis kekuatan gempa memakai satuan magnitudo sesuai rilis BMKG ("magnitudo 5,6"); hindari istilah "skala Richter".
- Gunakan istilah "korban meninggal" atau "korban jiwa" dan hindari diksi yang mengeksploitasi duka keluarga.
- Hindari deskripsi kondisi jenazah dan sebut nama korban hanya setelah dirilis resmi oleh pihak berwenang.
- Bedakan secara tegas antara status peringatan dini (Waspada, Siaga, Awas) dan dampak kejadian yang sudah berlangsung.
- Cantumkan nama ahli atau lembaga resmi saat menulis dugaan penyebab bencana (seperti alih fungsi lahan atau cuaca ekstrem).
- Bantah hoaks yang beredar dengan menyebut sumber klarifikasi resminya tanpa mengulang narasi hoaks pada judul.

## Bahasa

- Ikuti gaya selingkung media tujuan; jika tidak ada, gunakan EYD Edisi V dan KBBI. Tulis waktu dengan format "pukul 14.00 WIB" (sesuaikan zona waktu setempat).
- Hindari frasa pengisi dan kata sifat dramatis ("mencekam", "porak-poranda") kecuali dalam kutipan langsung narasumber.
- Gunakan kalimat pendek dan batasi satu paragraf untuk satu gagasan.

## Output

1. Naskah final: judul, lead, tubuh berita, dan kotak informasi layanan darurat.
2. Untuk Poles atau Edit: daftar perubahan singkat.
3. Daftar `[CEK: ...]` dan catatan jam pembaruan data terakhir (jika ada).

## Jangan

- Memperkirakan, membulatkan, atau merata-ratakan sendiri angka korban.
- Menulis prediksi bencana susulan tanpa rujukan resmi dari BMKG atau PVMBG.
