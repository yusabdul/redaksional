![Redaksional: skill menulis dan menyunting bahasa Indonesia untuk agen AI. Berita 5, Artikel 3, Akademik 2, Penyuntingan 2.](assets/thumbnail.png)

# Redaksional

12 skill (`SKILL.md`) redaksional berbahasa Indonesia untuk agen AI seperti Claude Code, Codex, Grok Build (dulu Cursor), dan Antigravity. Setiap skill bisa **menulis dari awal**, **memoles**, atau **mengedit**, dan selalu berakhir dengan naskah final, daftar perubahan, serta daftar fakta yang perlu dicek.

## Instalasi

```bash
# Semua skill
npx skills add yusabdul/redaksional

# Satu skill
npx skills add yusabdul/redaksional --skill berita-kriminal

# Lihat daftar skill
npx skills add yusabdul/redaksional --list
```

Setiap skill adalah satu folder berisi `SKILL.md` sesuai [spesifikasi Agent Skills](https://agentskills.io). Agen hanya membaca `name` dan `description` saat mulai, lalu membuka isi lengkapnya ketika permintaan cocok.

Secara bawaan skill dipasang ke folder proyek saat ini. Tambahkan `-g` agar tersedia di semua proyek.

### Agen AI

| Agen | Folder proyek | Folder global (`-g`) | Instalasi global |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `npx skills add yusabdul/redaksional -a claude-code -g` |
| Codex | `.agents/skills/` | `~/.agents/skills/` | `npx skills add yusabdul/redaksional -a codex -g` |
| Grok Build (dulu Cursor) | `.agents/skills/` | `~/.agents/skills/` | `npx skills add yusabdul/redaksional -a grok -g` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` | `npx skills add yusabdul/redaksional -a antigravity -g` |
| OpenCode | `.agents/skills/` | `~/.agents/skills/` | `npx skills add yusabdul/redaksional -a opencode -g` |

Agen lain yang membaca `.agents/skills/` juga bisa memakai skill ini. Jalankan `npx skills add yusabdul/redaksional` dan pilih agennya.

### Aplikasi chat

| Aplikasi | Cara |
| --- | --- |
| Claude (web, desktop, mobile) | Unggah ZIP per skill di Customize > Skills (lihat di bawah) |
| ChatGPT Business, Enterprise, Healthcare, Edu | Unggah skill di Plugins > Skills, jika diizinkan admin workspace |
| Aplikasi lain tanpa fitur skill | Salin isi `SKILL.md` ke awal percakapan. File di `references/` dan `scripts/` tidak ikut terbaca |

### Claude.ai

1. Jalankan `bash scripts/build-claude-zips.sh`. Hasilnya satu ZIP per skill di `dist/`.
2. Pastikan fitur eksekusi kode aktif di Settings > Capabilities.
3. Buka Customize > Skills, unggah ZIP skill yang diperlukan, lalu aktifkan.

Skill yang diunggah ke Claude.ai juga ikut tersedia di Claude Code jika masuk dengan akun yang sama.

## Cara pakai

Cukup minta seperti biasa. Agen memilih skill dari kata kunci di permintaan Anda. Agar pasti, sebutkan nama skill dan modenya:

- *"Pakai `berita-bencana`, mode Tulis. Bahannya rilis BNPB ini: ..."*
- *"Poles naskah ini dengan `opini`. Jangan ubah posisi saya."*
- *"`daftar-pustaka` mode Edit: cocokkan sitasi di naskah ini dengan daftar pustakanya, gaya APA 7."*

Hasilnya selalu tiga bagian: naskah final, daftar perubahan (untuk Poles dan Edit), dan daftar `[CEK: ...]` berisi fakta yang perlu Anda verifikasi sebelum terbit.

## Tiga mode di setiap skill

| Mode | Yang diubah | Yang tidak diubah |
| --- | --- | --- |
| Tulis | Naskah baru dari bahan mentah (rilis, catatan, transkrip, data) | Fakta: tidak ada yang dikarang |
| Poles | Ejaan, diksi, kalimat efektif, ritme | Fakta, struktur, sikap penulis |
| Edit | Struktur, kelengkapan, akurasi, etika, panjang | Posisi penulis (kecuali diminta) |

## Semua skill

### Berita

| Skill | Hasil | Contoh perintah |
| --- | --- | --- |
| [`berita-olahraga`](berita/berita-olahraga/SKILL.md) | Laporan pertandingan dengan skor, menit, dan nama yang dicocokkan ke sumber resmi | *"Tulis berita dari statistik laga ini pakai `berita-olahraga`"* |
| [`berita-bencana`](berita/berita-bencana/SKILL.md) | Berita bencana dengan angka korban bersumber BNPB/BPBD/BMKG dan jam data, plus kotak informasi layanan | *"Edit draf banjir ini dengan `berita-bencana`"* |
| [`berita-kriminal`](berita/berita-kriminal/SKILL.md) | Berita kasus dengan status hukum yang tepat, atribusi, dan perlindungan identitas korban dan anak | *"Cek etika naskah ini pakai `berita-kriminal`"* |
| [`berita-politik`](berita/berita-politik/SKILL.md) | Berita berimbang dengan kutipan akurat dan data survei lengkap metodologinya | *"Poles berita rapat DPR ini dengan `berita-politik`"* |
| [`gosip-seleb`](berita/gosip-seleb/SKILL.md) | Berita hiburan yang ringan, bersumber jelas, dan judulnya sesuai isi | *"Tulis berita dari unggahan Instagram ini pakai `gosip-seleb`"* |

### Artikel

| Skill | Hasil | Contoh perintah |
| --- | --- | --- |
| [`storytelling-majalah`](artikel/storytelling-majalah/SKILL.md) | Feature liputan dengan lede adegan, nut graf, dan penutup yang mengikat | *"Ubah catatan liputan ini jadi feature gaya majalah"* |
| [`profil-tokoh`](artikel/profil-tokoh/SKILL.md) | Artikel profil tokoh tematik tujuh lapisan dengan kutipan pembuka dan bukti dampak | *"Tulis profil tokoh dari transkrip wawancara ini pakai `profil-tokoh`"* |
| [`opini`](artikel/opini/SKILL.md) | Kolom dengan satu tesis, argumen bersumber, dan kontra-argumen yang dijawab | *"Edit opini saya ini, jangan ubah posisinya"* |

### Akademik

| Skill | Hasil | Contoh perintah |
| --- | --- | --- |
| [`abstrak-makalah`](akademik/abstrak-makalah/SKILL.md) | Abstrak Indonesia/Inggris sesuai batas kata, dengan hasil berangka dan kata kunci | *"Buat abstrak 200 kata dari skripsi ini, dua bahasa"* |
| [`daftar-pustaka`](akademik/daftar-pustaka/SKILL.md) | Daftar pustaka satu gaya dan tabel kecocokan sitasi dengan daftar | *"Rapikan daftar pustaka ini ke APA 7 dan cek sitasinya"* |

### Penyuntingan

| Skill | Hasil | Contoh perintah |
| --- | --- | --- |
| [`bahasa-bersih`](penyuntingan/bahasa-bersih/SKILL.md) | Teks yang jernih dan tidak terdengar seperti AI, dengan angka, kutipan, dan tingkat kepastian utuh; ejaan mengacu EYD Edisi V dan KBBI Daring | *"Manusiakan teks ini pakai `bahasa-bersih`, intensitas ketat"* |
| [`bahasa-teknis`](penyuntingan/bahasa-teknis/SKILL.md) | SOP, manual perakitan, dan spesifikasi perabot dengan satu tindakan per langkah dan peringatan di depan | *"Tulis SOP pengamplasan dari catatan ini pakai `bahasa-teknis`"* |

Kedua skill menyertakan `scripts/cek_gaya.py` (Python 3, tanpa dependensi) untuk memeriksa pola, panjang kalimat, dan, lewat `--compare ASLI HASIL`, angka, kode, URL, kutipan, serta kata ragu yang hilang.

## Alur kerja

1. **Berita cepat lalu laporan mendalam.** `berita-bencana` untuk pembaruan harian → `storytelling-majalah` untuk liputan kemanusiaan setelah masa tanggap darurat.
2. **Kasus hukum yang jadi isu politik.** `berita-kriminal` untuk perkaranya → `berita-politik` untuk tanggapan lembaga → `opini` untuk kolom analisis.
3. **Makalah siap kirim.** `abstrak-makalah` → `daftar-pustaka` (mode Edit untuk mencocokkan sitasi) → `bahasa-bersih` untuk sapuan akhir.
4. **Dokumen pabrik.** `bahasa-teknis` untuk SOP dan manual → `bahasa-bersih` hanya untuk bagian uraian, bukan langkah prosedur.

## Struktur repo

```
.claude-plugin/plugin.json   manifest plugin Claude Code
.cursor-plugin/plugin.json   manifest plugin Grok Build (dulu Cursor)
gemini-extension.json        manifest ekstensi Gemini CLI
berita/ artikel/ akademik/ penyuntingan/   folder kategori
  <nama-skill>/
    SKILL.md                 frontmatter + instruksi
templates/SKILL.md           titik awal skill baru
scripts/validate-skills.mjs  pemeriksa frontmatter dan manifest (jalan di CI)
scripts/build-claude-zips.sh pembuat arsip ZIP per skill untuk Claude.ai
evals/                       kasus uji untuk skill penyuntingan
assets/                      gambar README
```

Lihat [CONTRIBUTING.md](CONTRIBUTING.md) untuk menambah skill.

## Lisensi

MIT © [Yusuf Abdul Qohhar](https://yusabdul.com)
