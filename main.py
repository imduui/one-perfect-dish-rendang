#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to /output/entry.txt.

Dish: Rendang Daging Sapi (Padang, West Sumatra).
Stdlib only. Deterministic: the same bytes on every run.
"""

import os

RECIPE = """RENDANG DAGING SAPI — Padang, Sumatera Barat

Bahan (4 porsi):
- 1 kg daging sapi sandung lamur, potong 5 cm
- 1 liter santan kental dari 2 butir kelapa
- Bumbu halus: 10 cabai merah keriting, 8 bawang merah, 5 bawang putih, 3 cm jahe, 3 cm lengkuas, 3 cm kunyit, 1 sdt ketumbar
- 2 batang serai, memarkan; 3 daun jeruk; 2 daun kunyit; 1 daun salam; 1 potong kayu manis; 3 cengkih; 1 sdt garam; 1 sdt gula merah

Cara membuat:
1. Tumis bumbu halus dengan 2 sdm minyak di api sedang 5 menit sampai harum dan pecah minyak.
2. Masukkan daging, aduk hingga berubah warna.
3. Tuang santan dan semua rempah. Didihkan, lalu kecilkan api.
4. Masak api kecil 3-4 jam, aduk sesekali, sampai santan menyusut, berminyak, dan daging empuk berwarna cokelat gelap. Aduk sampai mendidih agar santan tidak pecah.
5. Sajikan hangat dengan nasi putih.

Dagingnya empuk berserat, kuahnya pekat dan berminyak, pedas-gurih dengan aroma serai dan daun jeruk — makin dalam rasanya keesokan harinya.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
