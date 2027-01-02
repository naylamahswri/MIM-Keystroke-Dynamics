import math

# (event.code, nama kolom CMU)
TOMBOL = [
    ("Period", "period"), ("KeyT", "t"), ("KeyI", "i"), ("KeyE", "e"),
    ("Digit5", "five"), ("KeyR", "Shift.r"), ("KeyO", "o"), ("KeyA", "a"),
    ("KeyN", "n"), ("KeyL", "l"), ("Enter", "Return"),
]
KODE = [k for k, _ in TOMBOL]

NAMA_FITUR = []
for i, (_, a) in enumerate(TOMBOL):
    NAMA_FITUR.append(f"H.{a}")
    if i < len(TOMBOL) - 1:
        b = TOMBOL[i + 1][1]
        NAMA_FITUR += [f"DD.{a}.{b}", f"UD.{a}.{b}"]


def ekstrak_fitur(data):
    tombol = [t for t in data["tombol"]
              if t["code"] not in ("ShiftLeft", "ShiftRight")]
    tombol.sort(key=lambda t: t["down"])
    if [t["code"] for t in tombol] != KODE:
        raise ValueError("Urutan tombol salah")

    # milidetik ke detik
    down = [float(t["down"]) / 1000 for t in tombol]
    up = [float(t["up"]) / 1000 for t in tombol]
    if not all(math.isfinite(v) for v in down + up):
        raise ValueError("Waktu tidak valid")

    fitur = []
    for i in range(len(TOMBOL)):
        if up[i] <= down[i]:
            raise ValueError("Waktu lepas tidak valid")
        fitur.append(up[i] - down[i])  # H
        if i < len(TOMBOL) - 1:
            fitur.append(down[i + 1] - down[i])  # DD
            fitur.append(down[i + 1] - up[i])  # UD
    return fitur
