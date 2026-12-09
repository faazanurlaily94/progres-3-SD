"""Pengujian otomatis kebenaran struktur data dan fitur. Jalankan: python tes_otomatis.py
(dict/set bawaan Python hanya dipakai di sini sebagai pembanding hasil, bukan di aplikasi)."""
import random
from models import Mahasiswa
from DS import DaftarData, LinkedList, Stack, Queue, BST, HashTable, Graph
from sistem import SistemAkademik

random.seed(2024)
lulus = 0


def cek(nama, kondisi):
    global lulus
    assert kondisi, "GAGAL: " + nama
    lulus += 1
    print("  [OK]", nama)


print("List")
d = DaftarData(); d.tambah(1); d.tambah(3); d.sisip(1, 2)
cek("tambah dan sisip", d.items == [1, 2, 3])
cek("ambil di luar batas = None", d.ambil(9) is None)

print("Linked List")
l = LinkedList()
for i in range(5): l.tambah_belakang(i)
l.hapus(4); l.tambah_belakang(9); l.hapus(0); l.tambah_depan(7)
isi, cur = [], l.head
while cur: isi.append(cur.data); cur = cur.next
cek("tambah/hapus awal-tengah-akhir", isi == [7, 1, 2, 3, 9] and l.tail.data == 9 and l.size == 5)

print("Stack dan Queue")
st = Stack(); [st.push(i) for i in range(3)]
cek("stack LIFO", [st.pop(), st.pop(), st.pop(), st.pop()] == [2, 1, 0, None])
q = Queue(); [q.enqueue(i) for i in range(100)]
cek("queue FIFO (100 data)", [q.dequeue() for _ in range(100)] == list(range(100)) and q.dequeue() is None)

print("BST (acak, dibandingkan dengan himpunan referensi)")
ok = True
for _ in range(200):
    t, ref = BST(), set()
    for _ in range(60):
        n = f"{random.randint(1, 40):07d}"
        if random.random() < 0.6:
            ok &= t.insert(Mahasiswa(n, "x", "p", 1)) == (n not in ref); ref.add(n)
        else:
            ok &= (t.delete(n) is not None) == (n in ref); ref.discard(n)
        ok &= [m.nim for m in t.inorder()] == sorted(ref) and t.size == len(ref)
cek("insert/delete/inorder konsisten (200 skenario)", ok)

t = BST()
for i in range(3000): t.insert(Mahasiswa(f"{i:07d}", "x", "p", 1))
cek("BST miring 3000 node: traversal tidak error (iteratif)",
    [m.nim for m in t.inorder()] == [f"{i:07d}" for i in range(3000)]
    and len(t.preorder()) == 3000 and len(t.postorder()) == 3000 and t.tinggi() == 3000)
t = BST()
for n in ["5", "3", "8", "2", "4", "7", "9"]: t.insert(Mahasiswa(n, "x", "p", 1))
cek("urutan preorder/inorder/postorder benar",
    [m.nim for m in t.preorder()] == list("5324879") and [m.nim for m in t.inorder()] == list("2345789")
    and [m.nim for m in t.postorder()] == list("2437985"))

print("Hash Table (acak, dibandingkan dengan dict referensi)")
ok = True
for _ in range(200):
    h = HashTable(kapasitas=random.choice([3, 5, 7]), batas_load=random.choice([0.75, 1.5, 100])); ref = {}
    for _ in range(80):
        k = f"IF{random.randint(100, 160)}"; op = random.random()
        if op < 0.5:
            ok &= h.insert(k, k + "x") == (k not in ref); ref.setdefault(k, k + "x")
        elif op < 0.75:
            ok &= h.delete(k) == ref.pop(k, None)
        else:
            ok &= h.search(k) == ref.get(k)
        ok &= h.jumlah == len(ref)
    ok &= all(h.search(k) == v for k, v in ref.items())
cek("insert/search/delete/resize konsisten (200 skenario)", ok)
h = HashTable(kapasitas=5, batas_load=0.75)
for i in range(4): h.insert(f"K{i}", i)
cek("resize terjadi saat load factor > 0.75", h.kapasitas == 10)

print("Graph")
g = Graph(berarah=True)
for k in "ABCDE": g.tambah_simpul(k)
for a, b in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]: g.tambah_sisi(a, b)
cek("BFS urutan benar", g.bfs("A") == ["A", "B", "C", "D", "E"])
cek("DFS urutan benar", g.dfs("A") == ["A", "B", "D", "E", "C"])
cek("graph berarah: B tidak menuju A", g.bfs("B") == ["B", "D", "E"])
u = Graph(berarah=False)
for k in "ABC": u.tambah_simpul(k)
u.tambah_sisi("A", "B"); u.tambah_sisi("B", "C")
cek("graph tidak berarah: sisi dua arah", u.bfs("C") == ["C", "B", "A"])
w = Graph(berarah=False, berbobot=True)
w.tambah_simpul("X"); w.tambah_simpul("Y"); w.tambah_sisi("X", "Y", 7)
cek("graph berbobot: bobot sama di kedua arah", w.bobot("X", "Y") == 7 and w.bobot("Y", "X") == 7)
cek("simpul/sisi kembar ditolak", not g.tambah_simpul("A") and not g.tambah_sisi("A", "B"))

g2 = Graph(berarah=True)
for k in "ABCDE": g2.tambah_simpul(k)
for a, b in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]: g2.tambah_sisi(a, b)
cek("hapus_sisi: B->D hilang", g2.hapus_sisi("B", "D") and g2.bfs("B") == ["B"] and g2.jumlah_sisi == 4)
cek("hapus_sisi pada sisi yang tidak ada ditolak", not g2.hapus_sisi("B", "D"))
cek("hapus_simpul: simpul dan sisinya hilang, indeks tetap benar",
    g2.hapus_simpul("C") and not g2.ada("C") and g2.bfs("A") == ["A", "B"] and g2.bfs("D") == ["D", "E"] and g2.jumlah_sisi == 2)
u.hapus_sisi("A", "B")
cek("hapus_sisi pada graph tidak berarah menghapus dua arah", u.bfs("A") == ["A"] and u.bfs("C") == ["C", "B"] and u.jumlah_sisi == 1)

print("Sistem (integrasi)")
s = SistemAkademik()
cek("tambah KRS lolos prasyarat", s.tambah_krs("2401001", "IF201").startswith("Berhasil"))
cek("tambah KRS ditolak: prasyarat kurang", "IF102" in s.tambah_krs("2401002", "IF201"))
cek("tambah KRS ditolak: sudah Lulus", "sudah pernah Lulus" in s.tambah_krs("2401001", "IF101"))
cek("tambah KRS ditolak: duplikat aktif", "sudah ada" in s.tambah_krs("2401001", "IF201"))
cek("batal lalu undo mengaktifkan lagi", s.batal_krs("KRS001").startswith("Dibatalkan") and "Aktif" in s.undo())
cek("undo tambah membatalkan", "Batal" in s.undo())
cek("undo saat stack kosong", s.undo().startswith("Tidak ada"))
s.tambah_krs("2401003", "IF101"); s.batal_krs("KRS002"); s.hapus_mahasiswa("2401003")
cek("undo ditolak jika mahasiswa sudah dihapus", s.undo().startswith("Undo gagal"))
cek("hapus mahasiswa ber-KRS aktif ditolak", "KRS Aktif" in (s.tambah_krs("2401008", "IF101"), s.hapus_mahasiswa("2401008"))[1])
cek("hapus MK yang menjadi prasyarat MK lain ditolak", "prasyarat bagi IF401" in s.hapus_mk("IF302"))
cek("prasyarat siklus ditolak", "siklus" in s.tambah_prasyarat("IF101", "IF401"))
s.daftar_antrean("2401002", "Isi KRS"); s.daftar_antrean("2401004", "Ubah KRS")
cek("antrean FIFO", s.layani_antrean() == "Melayani 2401002 - Isi KRS")

print("Sistem: huruf besar otomatis dan validasi input")
s = SistemAkademik()
cek("input huruf kecil dan spasi tetap terbaca", s.tambah_krs(" 2401004 ", "if302").startswith("Berhasil"))
cek("batal KRS dengan id huruf kecil", s.batal_krs("krs001").startswith("Dibatalkan"))
cek("cari mahasiswa/MK huruf kecil", s.cari_mahasiswa("2401001") is not None and s.cari_mk("if201") is not None)
cek("NIM kosong ditolak", "NIM" in s.tambah_mahasiswa("", "x", "y", 1))
cek("NIM bukan 7 angka ditolak", "NIM" in s.tambah_mahasiswa("99", "x", "y", 1) and "NIM" in s.tambah_mahasiswa("24A1001", "x", "y", 1))
cek("semester di luar 1-14 ditolak", "Semester" in s.tambah_mahasiswa("2401099", "x", "y", -5))
cek("SKS di luar 1-6 ditolak", "SKS" in s.tambah_mk("IF999", "Uji", -3))
cek("nama kosong ditolak", "Nama" in s.tambah_mahasiswa("2401099", "   ", "y", 1))
cek("layanan tidak dikenal ditolak", "tidak dikenal" in s.daftar_antrean("2401002", "makan siang"))
cek("layanan huruf kecil diterima", "masuk antrean" in s.daftar_antrean("2401002", "isi krs"))
cek("dosen: hapus dosen yang mengampu MK ditolak", "mengampu" in s.hapus_dosen("d001"))
s.tambah_dosen("d009", "Uji Dosen", "Jaringan")
cek("dosen: tambah, cari, atur pengampu", s.cari_dosen("D009") is not None and "diatur" in s.atur_pengampu("if203", "d009") and [m.kode for m in s.mk_diampu("D009")] == ["IF203"])
cek("dosen: hapus dosen tanpa MK berhasil", "dihapus" in s.hapus_dosen("D009"))
cek("tiap SistemAkademik punya data sendiri (tidak bocor antar instance)", SistemAkademik().cari_mk("IF203").id_dosen == "D002")
s2 = SistemAkademik()
cek("hapus MK memutus relasinya di graph", "dihapus" in s2.hapus_mk("IF204") and not s2.graph_prasyarat.ada("IF204") and len(s2.graph_prasyarat.bfs("IF401")) == 9)
cek("hapus relasi prasyarat", "dihapus" in s2.hapus_prasyarat("IF201", "IF102") and s2.cek_kelayakan("2401002", "IF201")[0])

print("Perbaikan hasil audit: riwayat yatim, kelulusan, antrean")
s = SistemAkademik()
cek("hapus mahasiswa ikut menghapus riwayat Lulus miliknya", "ikut dihapus" in s.hapus_mahasiswa("2401004") and not any(k.nim == "2401004" for k in s.daftar_krs.items))
s.tambah_mahasiswa("2401004", "Orang Baru", "Informatika", 1)
cek("NIM yang dipakai ulang tidak mewarisi riwayat Lulus", "belum terpenuhi" in s.cek_kelayakan("2401004", "IF302")[1])
s.daftar_antrean("2401001", "Isi KRS")
cek("hapus mahasiswa yang masih mengantre ditolak", "antrean" in s.hapus_mahasiswa("2401001"))
cek("antre dua kali untuk layanan yang sama ditolak", "sudah berada" in s.daftar_antrean("2401001", "isi krs"))
cek("antre untuk layanan lain diperbolehkan", "masuk antrean" in s.daftar_antrean("2401001", "Ubah KRS"))
cek("sebelum Lulus: IF201 ditolak untuk Budi", not s.cek_kelayakan("2401002", "IF201")[0])
s.tambah_krs("2401002", "IF102")
krs_id = s.daftar_krs.items[-1].id_krs
cek("tandai Lulus pada KRS Aktif berhasil", s.tandai_lulus(krs_id.lower()).startswith("Ditandai Lulus"))
cek("setelah Lulus, prasyarat terpenuhi dan IF201 boleh diambil", s.tambah_krs("2401002", "IF201").startswith("Berhasil"))
cek("tandai Lulus dua kali ditolak", "Hanya KRS berstatus Aktif" in s.tandai_lulus(krs_id))
cek("KRS yang sudah Lulus tidak bisa dibatalkan", "Hanya KRS berstatus Aktif" in s.batal_krs(krs_id))
cek("tandai Lulus id tidak ada ditolak", "tidak ditemukan" in s.tandai_lulus("KRS999"))
s.undo()                                              # undo TAMBAH IF201
cek("undo mengurutkan LIFO: LULUS dibatalkan setelah TAMBAH", "Undo LULUS berhasil" in s.undo() and s.daftar_krs.cari("id_krs", krs_id).status == "Aktif")
s.tambah_mk("IF500", "Topik Baru", 2)
s.tambah_krs("2401003", "IF500"); kid = s.daftar_krs.items[-1].id_krs; s.tandai_lulus(kid)
cek("MK dengan riwayat Lulus tidak bisa dihapus", "riwayat KRS" in s.hapus_mk("IF500"))
s.atur_pengampu("IF500", "D001")
cek("pengampu dapat dikosongkan dengan '-'", "dikosongkan" in s.atur_pengampu("if500", "-") and s.cari_mk("IF500").id_dosen == "-")

cek("angka/huruf non-ASCII ditolak (NIM, kode MK, ID dosen)",
    "NIM" in s.tambah_mahasiswa("\uff12\uff14\uff10\uff11\uff10\uff11\uff15", "x", "y", 1)
    and "Kode MK" in s.tambah_mk("\uff29\uff26\uff19\uff19\uff19", "x", 2)
    and "ID dosen" in s.tambah_dosen("\uff24\uff10\uff10\uff19", "x", "y"))
s.tambah_krs("2401001", "IF201")
cek("cek_kelayakan konsisten dengan tambah_krs untuk MK yang sudah Aktif", s.cek_kelayakan("2401001", "IF201") == (False, "MK ini sudah ada di KRS aktif mahasiswa."))

print("Uji acak konsistensi data (3000 operasi acak, invarian dicek tiap langkah)")
import random as _r


def periksa_invarian(sis):
    nims = [m.nim for m in sis.daftar_mhs.items]
    assert sorted(nims) == [m.nim for m in sis.bst_mhs.inorder()], "List mahasiswa != BST"
    kodes = sorted(m.kode for m in sis.daftar_mk.items)
    assert sis.hash_mk.jumlah == len(kodes) and all(sis.hash_mk.search(k) for k in kodes), "List MK != Hash Table"
    assert sorted(sis.graph_prasyarat.simpul) == kodes, "List MK != simpul Graph"
    aktif, lulus_set, ids = set(), set(), set()
    for k in sis.daftar_krs.items:
        assert sis.bst_mhs.search(k.nim) is not None, f"KRS yatim (mahasiswa hilang): {k}"
        assert sis.hash_mk.search(k.kode_mk) is not None, f"KRS yatim (MK hilang): {k}"
        assert k.id_krs not in ids, "ID KRS ganda"
        ids.add(k.id_krs)
        kunci = (k.nim, k.kode_mk)
        if k.status == "Aktif":
            assert kunci not in aktif, f"KRS Aktif ganda: {k}"
            aktif.add(kunci)
        elif k.status == "Lulus":
            assert kunci not in lulus_set, f"Lulus ganda: {k}"
            lulus_set.add(kunci)
    assert not (aktif & lulus_set), "MK Aktif sekaligus Lulus untuk mahasiswa yang sama"
    for nim, _ in sis.antrean.items[sis.antrean.depan:]:
        assert sis.bst_mhs.search(nim) is not None, "Antrean berisi mahasiswa yang sudah dihapus"
    for mk in sis.daftar_mk.items:
        assert mk.id_dosen == "-" or sis.cari_dosen(mk.id_dosen) is not None, "Pengampu menunjuk dosen yang tidak ada"
    g = sis.graph_prasyarat
    for nama in g.simpul:
        for t in g.adj[g.indeks.search(nama)]:
            tujuan = g.simpul[t[0]]
            assert nama not in g.bfs(tujuan), f"Siklus prasyarat: {nama} <-> {tujuan}"


rnd = _r.Random(99)
sis = SistemAkademik()
pool_nim = [f"24010{i:02d}" for i in range(1, 16)]
pool_mk = ["IF101", "IF102", "IF201", "IF202", "IF203", "IF204", "IF301", "IF302", "IF303", "IF401", "IF500", "IF501", "IF502"]
pool_dosen = ["D001", "D002", "D003", "D004", "D005"]
layanan = ["isi krs", "UBAH KRS", "Batal Krs"]
ok = True
try:
    for langkah in range(3000):
        a = rnd.random()
        if a < 0.07:   sis.tambah_mahasiswa(rnd.choice(pool_nim), "Uji", "Informatika", rnd.randint(1, 8))
        elif a < 0.10: sis.hapus_mahasiswa(rnd.choice(pool_nim))
        elif a < 0.28: sis.tambah_krs(rnd.choice(pool_nim), rnd.choice(pool_mk).lower())
        elif a < 0.36: sis.batal_krs(f"KRS{rnd.randint(1, max(1, sis.counter_krs)):03d}")
        elif a < 0.46: sis.tandai_lulus(f"KRS{rnd.randint(1, max(1, sis.counter_krs)):03d}")
        elif a < 0.58: sis.undo()
        elif a < 0.62: sis.tambah_mk(rnd.choice(pool_mk), "MK Uji", rnd.randint(1, 4), rnd.choice(pool_dosen + ["-"]))
        elif a < 0.66: sis.hapus_mk(rnd.choice(pool_mk))
        elif a < 0.71: sis.tambah_prasyarat(rnd.choice(pool_mk), rnd.choice(pool_mk))
        elif a < 0.75: sis.hapus_prasyarat(rnd.choice(pool_mk), rnd.choice(pool_mk))
        elif a < 0.85: sis.daftar_antrean(rnd.choice(pool_nim), rnd.choice(layanan))
        elif a < 0.90: sis.layani_antrean()
        elif a < 0.93: sis.tambah_dosen(rnd.choice(pool_dosen), "Dosen Uji", "Uji")
        elif a < 0.95: sis.hapus_dosen(rnd.choice(pool_dosen))
        else:          sis.atur_pengampu(rnd.choice(pool_mk), rnd.choice(pool_dosen + ["-"]))
        periksa_invarian(sis)
except Exception as e:
    ok = False
    print("   Gagal pada langkah", langkah, "->", type(e).__name__, e)
cek("3000 operasi acak: data tetap konsisten dan tidak ada error", ok)
print(f"   (KRS akhir: {sis.daftar_krs.ukuran()}, mahasiswa: {sis.daftar_mhs.ukuran()}, MK: {sis.daftar_mk.ukuran()})")

print("Fitur KRS per mahasiswa")
s = SistemAkademik()
cek("krs_mahasiswa: riwayat Lulus milik Dina tampil (5 catatan)", len(s.krs_mahasiswa("2401004")) == 5)
cek("krs_mahasiswa: mahasiswa tanpa KRS = list kosong", s.krs_mahasiswa("2401003") == [])
cek("krs_mahasiswa: mahasiswa tidak ada = None", s.krs_mahasiswa("0000000") is None)
s.tambah_krs("2401003", "if101")
cek("krs_mahasiswa: KRS baru ikut tampil (huruf kecil terbaca)", [k.kode_mk for k in s.krs_mahasiswa(" 2401003 ")] == ["IF101"])

print(f"\nSEMUA {lulus} PENGUJIAN LULUS")
