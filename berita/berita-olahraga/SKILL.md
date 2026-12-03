---
name: berita-olahraga
description: Tulis, poles, atau edit berita olahraga (laporan laga, transfer, klasemen) dengan skor, menit, dan nama terverifikasi. Use when diminta berita olahraga atau match report.
metadata:
  version: 1.0.0
  author: yusabdul
  source: https://github.com/yusabdul/redaksional
---

# Berita olahraga

Berita olahraga menjawab tiga hal utama: siapa menang, bagaimana jalannya pertandingan, dan apa dampaknya pada klasemen atau turnamen. Run selesai jika menghasilkan naskah final dengan seluruh skor, waktu kejadian, dan nama atlet yang sudah dicocokkan ke sumber resmi. Naskah penuh kata sifat tanpa data pertandingan dianggap gagal.

## Pilih mode

- **Tulis**: dari bahan mentah (rilis resmi, statistik laga, catatan liputan, transkrip konferensi pers). Jika bahan belum ada, minta dulu. Jangan mengarang skor, menit, kutipan, atau nama atlet.
- **Poles**: bahasa saja (ejaan, diksi, kalimat efektif, ritme). Fakta, urutan, dan sudut pandang tetap.
- **Edit**: struktur, kelengkapan data, akurasi, dan panjang naskah. Paragraf boleh dipindah atau dipangkas, dan data meragukan ditandai.

Jika mode tidak disebut: draf + "rapikan/poles" → Poles; draf + "edit/perbaiki/cek" → Edit; tanpa draf → Tulis.

## Langkah

1. Kumpulkan data inti sesuai cabang olahraga: skor akhir, pencetak poin dan waktunya (menit untuk sepak bola, gim/set untuk bulu tangkis atau tenis, kuarter untuk basket, lap untuk balap, ronde untuk bela diri), kartu atau penalti, lokasi pertandingan, tanggal, serta nama kompetisi dan babaknya.
2. Cocokkan seluruh angka dan ejaan nama atlet ke sumber resmi penyelenggara atau federasi (PSSI, LIB, BWF, FIM/MotoGP, NBA, dan sejenisnya). Data yang belum terverifikasi ditandai `[CEK: ...]`.
3. Susun lead berisi hasil akhir dan dampaknya dalam satu kalimat (perubahan posisi klasemen, tiket babak berikutnya, atau rekor baru).
4. Urutkan tubuh berita mulai dari momen penentu secara kronologis, statistik pendukung, lalu kutipan pelatih atau atlet.
5. Tutup berita dengan jadwal pertandingan berikutnya atau posisi terbaru di klasemen.

## Aturan genre

- Tulis nama lengkap atlet atau pelatih pada sebutan pertama, lalu gunakan nama belakang atau nama panggilan yang lazim.
- Tulis satuan waktu pertandingan dengan angka ("menit ke-67", "gim kedua", "lap ke-14") dan jadwal mulai lengkap dengan zona waktu ("pukul 19.30 WIB").
- Pertahankan kutipan langsung sesuai ucapan narasumber; tandai terjemahan kutipan bahasa asing sebagai terjemahan bebas jika tidak memakai rilis resmi.
- Gunakan padanan bahasa Indonesia yang sudah baku (tendangan penalti, tendangan bebas, kartu merah) dan miringkan istilah asing yang belum punya padanan umum.
- Batasi jargon dramatis ("laga sengit", "tampil trengginas") kecuali didukung langsung oleh statistik laga.

## Bahasa

- Ikuti gaya selingkung media tujuan; jika tidak ada, gunakan EYD Edisi V dan KBBI.
- Hindari frasa pengisi ("Tak hanya itu", "Menariknya", "Perlu diketahui", "Hal ini menunjukkan", "Tak dapat dimungkiri").
- Batasi satu paragraf untuk satu gagasan dengan maksimal 3 kalimat.

## Output

1. Naskah final: judul (maksimal 70 karakter), lead, dan tubuh berita.
2. Untuk Poles atau Edit: daftar perubahan singkat.
3. Daftar `[CEK: ...]` untuk data pertandingan yang belum terverifikasi (jika ada).

## Jangan

- Mengarang skor, statistik pertandingan, kutipan, atau nilai transfer pemain.
- Menyebut rumor transfer sebagai kepastian tanpa menyebut sumbernya.
