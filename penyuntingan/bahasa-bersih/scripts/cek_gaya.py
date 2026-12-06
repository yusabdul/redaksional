#!/usr/bin/env python3
"""cek_gaya: linter heuristik kecil untuk ciri teks AI dan gaya bahasa lugas (Indonesia).

Bagian dari skill bahasa-bersih. Ia menunjukkan tempat yang perlu dilihat.
Ia bukan detektor AI dan bukan penilai makna. Tanpa dependensi. Python 3.8+.

Pemakaian:
    python cek_gaya.py BERKAS [BERKAS ...]
    python cek_gaya.py --ketat BERKAS          batas 20 kata per kalimat
    python cek_gaya.py --maks-kata 35 BERKAS   batas sendiri (mis. naskah akademik)
    python cek_gaya.py --compare ASLI HASIL    angka, kode, URL, kutipan, kata ragu yang hilang
    python cek_gaya.py --json BERKAS
    cat draf.txt | python cek_gaya.py -

Kode keluar: 0 bila temuan <= --maks-temuan (bawaan 0), 1 bila lebih, 2 bila salah pakai.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict

# Daftar kerja. Dugaan awal, belum divalidasi korpus. Sesuaikan dengan sampel nyata.
FRASA = {
    "perlu dicatat bahwa": ("P4", "hapus; mulai dari inti"),
    "perlu diingat bahwa": ("P4", "hapus, kecuali awal peringatan keselamatan"),
    "mari kita selami": ("P4", "hapus"),
    "tahukah anda": ("P4", "hapus"),
    "pada intinya": ("P3", "ganti dengan klaim spesifik"),
    "sejatinya": ("P3", "ganti dengan klaim spesifik"),
    "pada hakikatnya": ("P3", "ganti dengan klaim spesifik"),
    "jangan salah paham": ("P5", "hapus bila tidak ada yang berkeberatan"),
    "para ahli sepakat": ("P16", "sebut siapa berkata apa, atau [ISI: sumber]"),
    "berbagai penelitian": ("P16", "sebut siapa berkata apa, atau [ISI: sumber]"),
    "di era digital": ("P11", "hapus atau sebut konteks konkret"),
    "dalam era digital": ("P11", "hapus atau sebut konteks konkret"),
    "memainkan peran": ("P11", "pakai kata kerja langsung"),
    "semoga membantu": ("P18", "hapus pembungkus obrolan"),
    "semoga bermanfaat": ("P18", "hapus pembungkus obrolan"),
    "pertanyaan bagus": ("P18", "hapus pembungkus obrolan"),
    "berikut adalah": ("P18", "tulis isinya langsung"),
    "itulah kekuatan": ("P2", "hapus penutup yang mengulang"),
    "dapat berpotensi": ("P9", "simpan satu kualifikator"),
    "dapat disimpulkan bahwa": ("P2", "periksa apakah mengulang paragraf sebelumnya"),
}
KATA = {
    "krusial": "P11", "holistik": "P11", "lanskap": "P11", "sinergi": "P11",
    "transformatif": "P11", "revolusioner": "P11", "tonggak": "P11",
    "mengoptimalkan": "P11", "menghadirkan": "P11", "memukau": "P15",
}
POLA = [
    (re.compile(r"\b(tidak|bukan)\s+(hanya|sekadar|sekedar|semata-mata)\b[^.!?\n]{0,120}?\b(tetapi|tapi|melainkan)\b", re.I),
     "P1", "Bukan X, melainkan Y: nyatakan intinya"),
    (re.compile(r"[—–]|\s--\s"), "P8", "tanda pisah: pakai titik, koma, titik dua, atau kurung"),
    (re.compile(r";"), "S9", "titik koma: pecah jadi kalimat atau daftar"),
    (re.compile(r"\bmelakukan\s+(peng|pem|pen|pe)[a-z]+", re.I), "S6", "kata kerja langsung (melakukan pengecekan -> memeriksa)"),
    (re.compile(r"\b(\w+an)\s+(pe\w+an)\s+(pe\w+an)\b", re.I), "S6", "tumpukan nominalisasi"),
]
RAGU = [
    "mungkin", "kemungkinan", "biasanya", "umumnya", "sebagian besar", "sering",
    "dapat", "cenderung", "diperkirakan", "sekitar", "hampir", "sebaiknya", "diduga",
]
SINGKATAN = re.compile(r"\b(dll|dsb|dst|dkk|mis|hlm|no|tgl|yg|dr|prof|ir|sdr|bpk|ibu|ed|vol|cf|et al)\.$", re.I)


@dataclass
class Temuan:
    aturan: str
    kode: str
    baris: int
    pesan: str
    cuplikan: str


def bersihkan(teks: str) -> str:
    """Kosongkan blok kode dan kode sebaris agar tidak diperiksa (panjang tetap)."""
    def kosong(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    teks = re.sub(r"```.*?```", kosong, teks, flags=re.S)
    teks = re.sub(r"`[^`\n]*`", kosong, teks)
    teks = re.sub(r"https?://[^\s]*[^\s.,;:!?)\]]", kosong, teks)
    return teks


def kalimat(teks: str):
    """Hasilkan (kalimat, nomor_baris_awal). Sederhana; singkatan umum dilindungi."""
    for m in re.finditer(r"[^\n]+", teks):
        baris_teks = m.group(0)
        if re.match(r"\s*(#|\||[-*]\s|\d+\.\s)", baris_teks) and len(baris_teks.split()) < 4:
            continue
        no = teks.count("\n", 0, m.start()) + 1
        lindung = re.sub(r"(\d)[.,](\d)", lambda x: x.group(1) + "\u0000" + x.group(2), baris_teks)
        bagian, awal = [], 0
        for s in re.finditer(r"[.!?]+(\s+|$)", lindung):
            potong = lindung[awal:s.end()]
            if SINGKATAN.search(potong.strip()):
                continue
            bagian.append(potong.replace("\u0000", ","))
            awal = s.end()
        sisa = lindung[awal:]
        if sisa.strip():
            bagian.append(sisa.replace("\u0000", ","))
        for b in bagian:
            if b.strip():
                yield b.strip(), no


def jumlah_kata(k: str) -> int:
    return len(re.findall(r"[A-Za-z0-9À-ÿ][\w'’./%-]*", k))


def periksa(teks: str, maks_kata: int) -> list:
    teks = bersihkan(teks)
    baris = teks.split("\n")
    out = []
    bawah = teks.lower()
    for frasa, (kode, saran) in FRASA.items():
        for m in re.finditer(re.escape(frasa), bawah):
            no = teks.count("\n", 0, m.start()) + 1
            out.append(Temuan("frasa", kode, no, f'"{frasa}": {saran}', baris[no - 1].strip()[:90]))
    for kata, kode in KATA.items():
        for m in re.finditer(r"\b" + kata + r"\b", bawah):
            no = teks.count("\n", 0, m.start()) + 1
            out.append(Temuan("kata", kode, no, f'"{kata}": kata favorit AI (dugaan); pakai kata lugas', baris[no - 1].strip()[:90]))
    for rx, kode, pesan in POLA:
        for m in rx.finditer(teks):
            no = teks.count("\n", 0, m.start()) + 1
            out.append(Temuan("pola", kode, no, pesan, baris[no - 1].strip()[:90]))
    for k, no in kalimat(teks):
        n = jumlah_kata(k)
        if n > maks_kata:
            out.append(Temuan("panjang", "S2", no, f"kalimat {n} kata (batas {maks_kata})", k[:90]))
    # kalimat dibuka sama tiga kali berturut-turut (P7)
    awal = [(k.split()[0].lower() if k.split() else "", no) for k, no in kalimat(teks)]
    for i in range(len(awal) - 2):
        if awal[i][0] and awal[i][0] == awal[i + 1][0] == awal[i + 2][0] and len(awal[i][0]) > 2:
            out.append(Temuan("irama", "P7", awal[i][1], f'tiga kalimat berturut-turut dibuka "{awal[i][0]}"', ""))
    return sorted(out, key=lambda t: (t.baris, t.kode))


# --- Perbandingan fidelitas ---

def ambil(teks: str):
    angka = set(re.findall(r"\d+(?:[.,]\d+)*\+?%?", teks))
    kode = set(re.findall(r"`([^`\n]+)`", teks))
    url = set(u.rstrip(".,;:!?") for u in re.findall(r"https?://[^\s)\]>\"']+", teks))
    kutip = set(q.strip() for q in re.findall(r"[\"“”]([^\"“”\n]{6,})[\"“”]", teks))
    bawah = teks.lower()
    ragu = {r: len(re.findall(r"\b" + re.escape(r) + r"\b", bawah)) for r in RAGU}
    return angka, kode, url, kutip, ragu


def banding(asli: str, hasil: str) -> list:
    a, h = ambil(asli), ambil(hasil)
    out = []
    for nama, ia, ih in (("angka", a[0], h[0]), ("kode", a[1], h[1]), ("url", a[2], h[2]), ("kutipan", a[3], h[3])):
        for x in sorted(ia - ih):
            out.append(Temuan(f"fidelitas-{nama}", "F", 0, f"ada di asli, tidak ada di hasil: {x}", ""))
    for r in RAGU:
        if a[4][r] > 0 and h[4][r] == 0:
            out.append(Temuan("fidelitas-ragu", "F", 0, f'kata ragu "{r}" hilang; periksa tingkat kepastian', ""))
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Linter heuristik ciri teks AI dan gaya lugas (Indonesia).")
    p.add_argument("berkas", nargs="*", help="berkas teks, atau - untuk stdin")
    p.add_argument("--ketat", action="store_true", help="batas 20 kata per kalimat")
    p.add_argument("--maks-kata", type=int, default=None, help="batas kata per kalimat")
    p.add_argument("--compare", nargs=2, metavar=("ASLI", "HASIL"), help="bandingkan fidelitas")
    p.add_argument("--maks-temuan", type=int, default=0)
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    def baca(path):
        return sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()

    try:
        if a.compare:
            temuan = {a.compare[1]: banding(baca(a.compare[0]), baca(a.compare[1]))}
        elif a.berkas:
            batas = a.maks_kata or (20 if a.ketat else 25)
            temuan = {f: periksa(baca(f), batas) for f in a.berkas}
        else:
            p.error("beri berkas atau --compare")
    except OSError as e:
        print(f"galat: {e}", file=sys.stderr)
        return 2

    total = sum(len(v) for v in temuan.values())
    if a.json:
        print(json.dumps({f: [asdict(t) for t in v] for f, v in temuan.items()}, ensure_ascii=False, indent=2))
    else:
        for f, v in temuan.items():
            for t in v:
                lok = f"{f}:{t.baris}" if t.baris else f
                print(f"{lok} [{t.kode}] {t.pesan}" + (f"\n    {t.cuplikan}" if t.cuplikan else ""))
        print(f"{total} temuan")
    return 0 if total <= a.maks_temuan else 1


if __name__ == "__main__":
    sys.exit(main())
