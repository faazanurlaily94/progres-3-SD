"""Ilustrasi 4 variasi graph pada domain akademik (data simulasi)."""
from DS import Graph


def _judul(teks):
    print("\n--- " + teks + " ---")


def contoh_variasi():
    # A. Berarah, tidak berbobot (jenis graph utama proyek)
    _judul("A. BERARAH, TIDAK BERBOBOT: MK -> prasyarat")
    a = Graph(berarah=True, berbobot=False)
    for k in ["IF101", "IF201", "IF301"]:
        a.tambah_simpul(k)
    a.tambah_sisi("IF201", "IF101")
    a.tambah_sisi("IF301", "IF201")
    a.tampil()
    print("  BFS dari IF301:", " ".join(a.bfs("IF301")))
    print("  BFS dari IF101:", " ".join(a.bfs("IF101")), "(IF101 tidak punya prasyarat)")
    print("  Arah penting: IF201 -> IF101 tidak sama dengan IF101 -> IF201.")

    # B. Tidak berarah, tidak berbobot
    _judul("B. TIDAK BERARAH, TIDAK BERBOBOT: MK yang jadwalnya bentrok")
    b = Graph(berarah=False, berbobot=False)
    for k in ["IF201", "IF202", "IF203", "IF204"]:
        b.tambah_simpul(k)
    b.tambah_sisi("IF201", "IF202")
    b.tambah_sisi("IF202", "IF203")
    b.tampil()
    print("  BFS dari IF203:", " ".join(b.bfs("IF203")))
    print("  Tiap sisi muncul di dua daftar (IF201-IF202 ada di IF201 dan di IF202).")

    # C. Berarah, berbobot
    _judul("C. BERARAH, BERBOBOT: MK -> prasyarat, bobot = SKS prasyarat")
    c = Graph(berarah=True, berbobot=True)
    for k in ["IF101", "IF102", "IF201", "IF301"]:
        c.tambah_simpul(k)
    c.tambah_sisi("IF201", "IF101", 3)
    c.tambah_sisi("IF201", "IF102", 3)
    c.tambah_sisi("IF301", "IF201", 4)
    c.tampil()
    total = c.bobot("IF301", "IF201") + c.bobot("IF201", "IF101")
    print(f"  Jalur IF301 -> IF201 -> IF101: total bobot = {total} SKS prasyarat.")

    # D. Tidak berarah, berbobot
    _judul("D. TIDAK BERARAH, BERBOBOT: jarak antar gedung kuliah (meter)")
    d = Graph(berarah=False, berbobot=True)
    for g in ["Gedung A", "Gedung B", "Gedung C"]:
        d.tambah_simpul(g)
    d.tambah_sisi("Gedung A", "Gedung B", 120)
    d.tambah_sisi("Gedung B", "Gedung C", 80)
    d.tambah_sisi("Gedung A", "Gedung C", 250)
    d.tampil()
    lewat_b = d.bobot("Gedung A", "Gedung B") + d.bobot("Gedung B", "Gedung C")
    print(f"  A -> C langsung = {d.bobot('Gedung A', 'Gedung C')} m, lewat B = {lewat_b} m.")
    print("  Bobot sama di kedua arah (A-B = B-A = 120).")
