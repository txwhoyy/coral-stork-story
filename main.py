#!/usr/bin/env python3
"""Atap Payung untuk Si Cokelat.

Menulis satu cerita pendek berbahasa Indonesia ke /output/entry.txt
untuk bounty make.fun 'Cerita Pendek Terbaik untuk Animasi AI'.
"""

import os

STORY = (
    "Dito, sembilan tahun, punya satu musuh: hujan. Setiap sore hujan mengguyur "
    "gang sempit di belakang pasar, dan Cokelat, anjing kurus berbulu cokelat, "
    "meringkuk di bawah gerobak bakso, menggigil.\n"
    "\n"
    "Suatu pagi Dito menemukan payung patah di tempat sampah. Lalu satu lagi. "
    "Dan satu lagi. Ia menyeretnya pulang, dan dengan benang jahit ibunya, ia "
    "menyambung kain-kain itu satu per satu.\n"
    "\n"
    "Tiga hari kemudian, di sudut gang, berdirilah atap tambal sulam warna-warni: "
    "merah, kuning, biru — ditopang empat batang bambu, dengan satu tambalan "
    "bergambar bebek yang tersenyum. Dito menyeret kardus bekas, meletakkan "
    "mangkuk air, dan memanggil, \"Cokelat!\"\n"
    "\n"
    "Anjing itu mengendus, lalu masuk dan meringkuk di tempat kering.\n"
    "\n"
    "Malam itu hujan turun deras. Dito mengintip dari jendela: atapnya bertahan, "
    "dan Cokelat tidur nyenyak.\n"
    "\n"
    "Pagi harinya, Pak RT — orang yang dulu mengusir Cokelat dengan sapu — "
    "meletakkan payung patah di depan pintu Dito. Di atasnya ada catatan: "
    "\"Buat tambah atapnya. Besok saya bawa dua lagi.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"Wrote /output/entry.txt ({len(STORY)} characters)")


if __name__ == "__main__":
    main()
