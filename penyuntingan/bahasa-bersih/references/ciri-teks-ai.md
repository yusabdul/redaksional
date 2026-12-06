# Tahap 1: ciri teks AI, entri lengkap

Rujukan untuk `SKILL.md`. Baca bila sebuah kasus tidak jelas.

**Catatan penting tentang daftar ini.** Kode P1 sampai P18 disusun sebagai daftar kerja bahasa Indonesia dari pengamatan umum. Daftar ini belum divalidasi dengan korpus teks nyata, dan kata-kata di P11 adalah dugaan awal. Kebiasaan kata berubah tiap rilis model, sedangkan kebiasaan struktur bertahan. Tambahkan ciri baru hanya setelah Anda melihatnya berulang di sampel nyata, dan hapus yang ternyata sering dipakai penulis manusia.

## A. Menata panggung, bukan menyatakan

### P1. Bukan X, melainkan Y

**Perhatikan:** tidak hanya X, tetapi juga Y; bukan sekadar X, melainkan Y; "Ini bukan berarti X. Ini berarti Y." (dua kalimat); ekor negatif pendek ("..., tanpa repot").
**Masalah:** Separuh negatif menyebut sesuatu yang tidak diklaim siapa pun, sehingga separuh positif terdengar lebih besar. Ia menambah bobot, bukan klaim.
**Sebelum:**
> Ini bukan sekadar alat build yang lebih cepat, melainkan cara baru memikirkan pipeline Anda.
**Sesudah:**
> Alat build menyimpan hasil tiap langkah, jadi build ulang setelah perubahan kecil selesai dalam hitungan detik.
**Sengaja dipertahankan:** "Tidak hanya murah, tetapi juga tahan lama" bila murah dan tahan lama memang dua klaim yang masing-masing didukung sumber.

### P2. Penutup satu baris dan kalimat pecahan

**Perhatikan:** satu kalimat sebagai paragraf yang mengulang paragraf sebelumnya; "Itulah kekuatan ..."; penutup yang sama di beberapa bagian; deretan pecahan ("Tanpa setup. Tanpa konfigurasi. Tanpa menunggu.").
**Masalah:** Baris itu meminta pembaca berhenti pada klaim, bukan menambah klaim. Kalimat pendek boleh bila membawa fakta baru.
**Sebelum:**
> Kami memindahkan API ke edge worker. Latensi turun jadi 40 ms. Tanpa cold start. Tanpa region. Tanpa alasan.
> Itulah kekuatan edge.
**Sesudah:**
> Kami memindahkan API ke edge worker. Latensi turun jadi 40 ms dan cold start berhenti, karena kode kini berjalan di setiap region.

### P3. Ungkapan yang terdengar dalam

**Perhatikan:** pada intinya, sejatinya, pada hakikatnya, yang sesungguhnya penting, X adalah jantung dari Y.
**Masalah:** Poin biasa didandani seolah kebenaran tersembunyi. Dandanannya tidak menambah detail.
**Sebelum:** Pada hakikatnya, pelatihan karyawan adalah jantung dari keberhasilan perusahaan.
**Sesudah:** Karyawan yang dilatih membuat lebih sedikit kesalahan pada pekerjaan baru. `[CEK: sumber data, bila ada]`

### P4. Pembuka panggung

**Perhatikan:** Mari kita selami, perlu dicatat bahwa, perlu diingat bahwa, tahukah Anda, simak penjelasannya.
**Masalah:** Kalimat yang tidak berisi apa-apa. Hapus dan mulai dari inti.
**Catatan:** "Perlu diingat" boleh bila mengawali peringatan keselamatan yang memang harus diingat. Dalam kasus itu, pindahkan ke format peringatan (lihat `bahasa-teknis`).

### P5. Membantah lawan yang tidak ada

**Perhatikan:** Jangan salah paham, banyak yang mengira, mungkin Anda berpikir.
**Masalah:** Pembaca tidak berkata apa-apa. Pertahankan bantahan hanya jika ada pihak di konteks yang memang mengajukan keberatan.

## B. Irama menurut rumus

### P6. Tiga serangkai paksa

**Sebelum:** Dasbor baru ini cepat, intuitif, dan andal.
**Sesudah:** Dasbor baru memuat dalam kurang dari satu detik dan menampilkan semua peringatan dalam satu halaman. `[CEK: angka]`
**Aturan:** Tiga butir boleh bila sumber memang menyebut tiga hal. Jika daftar itu klaim sumber, pertahankan isinya.

### P7. Awalan kalimat berulang (lemah bila sendiri)

Gabungkan kalimat, atau mulai dari tindakannya.

### P8. Tanda pisah di mana-mana

Tanda pisah panjang menggantikan koma, titik dua, atau tanda kurung. Ganti sesuai fungsinya. Biarkan tanda hubung di kata ulang, rentang angka, kode, dan URL.

### P9. Kualifikator bertumpuk (lemah bila sendiri)

**Sebelum:** Hal ini dapat berpotensi menyebabkan masalah dalam beberapa kasus.
**Sesudah:** Hal ini dapat menyebabkan masalah. Satu kualifikator cukup bila sumber mendukungnya.

### P10. Pasif tanpa pelaku (lemah bila sendiri)

**Sebelum:** Token divalidasi oleh gerbang sebelum permintaan diteruskan.
**Sesudah:** Gerbang memvalidasi token. Lalu ia meneruskan permintaan.
**Catatan:** Di bagian metode makalah, "Data dianalisis dengan uji t" adalah konvensi. Biarkan bila pelaku jelas dari konteks.

## C. Pembesaran dan otoritas pinjaman

### P11. Kata favorit AI

**Perhatikan (dugaan awal, belum divalidasi):** krusial, holistik, lanskap, sinergi, tonggak, transformatif, revolusioner, mengoptimalkan, menghadirkan, di era digital, dalam era ... ini.
**Perbaikan:** Pakai kata lugas: "penting" bila memang penting dan ada alasannya, "mengatur" atau "memperbaiki" bukan "mengoptimalkan", "ada" atau "menyediakan" bukan "menghadirkan". Jika kata itu istilah teknis bidangnya (misalnya "holistik" dalam kerangka keperawatan), biarkan.

### P12. Kebermaknaan yang digelembungkan

**Sebelum:** Versi 2.0 menandai momen penting yang mencerminkan pergeseran besar menuju perkakas yang mengutamakan pengembang.
**Sesudah:** Versi 2.0 menambah CLI dan menghentikan dukungan Node 16.

### P13. Kaitan samar

**Perhatikan:** berkaitan dengan, terkait erat dengan. Sebut hubungan yang disebut sumber (menyebabkan, mendahului, mengatur). Jangan mengarang hubungan.

### P14. Penumpang "memastikan" dan "sehingga"

**Sebelum:** Atap miring ini mengalirkan air hujan, memastikan bangunan tetap kering dan memperpanjang usia struktur.
**Sesudah:** Atap miring mengalirkan air hujan. `[CEK: sumber untuk klaim usia struktur]`

### P15. Bahasa iklan

**Perhatikan:** memukau, kelas dunia, menghadirkan kemewahan, terletak di jantung kota.
**Perbaikan:** Sebut apa benda itu dan apa fungsinya. Bila sumber tidak memuat fakta, jangan mengisinya: minta datanya atau beri `[ISI: ...]`.

### P16. Otoritas pinjaman

**Perhatikan:** para ahli sepakat, berbagai penelitian menunjukkan, laporan industri mencatat.
**Perbaikan:** Sebut siapa berkata apa dan kapan, atau beri `[ISI: sitasi (Penulis, tahun)]`. Jangan pernah mengarang sumber.

### P17. Menghindari "adalah"

**Perhatikan:** merupakan atau menjadi sebagai pengganti "adalah" ("Jakarta merupakan ibu kota"). "Merupakan" sendiri tidak salah. Tandai hanya bila muncul berulang di satu paragraf.

## D. Format, sisa obrolan, dan pembaca yang salah

### P18. Sisa chatbot, teks tentang dokumen, dan format hiasan

**Perhatikan:** "Tentu!", "Pertanyaan bagus!", "Semoga membantu", "Berikut adalah", "Tabel berikut membandingkan"; label tebal di tiap butir daftar; judul Title Case, emoji, atau panah.
**Perbaikan:** Hapus pembungkusnya dan simpan isinya. Tulis tentang pokoknya, bukan dokumennya. Pakai judul huruf kecil kecuali huruf pertama. Tebal hanya untuk peringatan dan label antarmuka.
