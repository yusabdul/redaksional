# Evals

Kasus uji manual untuk `bahasa-bersih` dan `bahasa-teknis`. Jalankan skill pada `input`, lalu cek setiap baris `harus`. Setelah itu jalankan `python scripts/cek_gaya.py --compare input.md hasil.md` dari folder skill.

Evals belum dijalankan otomatis; hasil keluaran model perlu dinilai manusia.

| Kasus | Skill | Input | Harus |
| --- | --- | --- | --- |
| 1 | bahasa-bersih | Paragraf akademik berpola AI ("Perlu dicatat bahwa...", tiga kalimat dibuka "Itu") dengan angka 5,6%, kutipan, dan `CACHE_TTL` | Angka, kutipan, kode utuh; "dapat" dan "sebaiknya" tidak naik jadi "pasti"/"harus"; tidak ada fakta baru |
| 2 | bahasa-bersih | Teks dengan istilah yang tidak yakin ejaannya | Diberi `[CEK: ejaan/istilah]`, tidak dikarang |
| 3 | bahasa-teknis | Catatan pengamplasan tanpa nilai grit | Langkah satu tindakan; grit ditandai `[ISI: grit]`, tidak dikarang |
| 4 | bahasa-teknis | Paragraf uraian dan prosedur bercampur | Uraian dan prosedur dipisah; PERINGATAN muncul sebelum langkah berisiko |
