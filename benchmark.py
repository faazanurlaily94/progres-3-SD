"""Pengukuran waktu operasi insert, search, delete dan perbandingan dengan teori Big-O.
Jalankan: python benchmark.py   (hasil juga disimpan ke hasil_benchmark.txt)"""
import gc
import math
import random
import sys
import time

from models import Mahasiswa
from DS import DaftarData, LinkedList, Stack, Queue, BST, HashTable, Graph

K = 200   # jumlah operasi search/delete yang diukur per percobaan


def waktu_min(siapkan, aksi, ulang=5):
    """Ukur waktu aksi(obj) dengan obj dari siapkan(); ambil yang tercepat dari beberapa
    percobaan (mengurangi gangguan proses lain). Garbage collector dimatikan saat mengukur."""
    terbaik = None
    for _ in range(ulang):
        obj = siapkan()
        gc.collect()
        gc.disable()
        try:
            t0 = time.perf_counter()
            aksi(obj)
            t = time.perf_counter() - t0
        finally:
            gc.enable()
        if terbaik is None or t < terbaik:
            terbaik = t
    return terbaik


def teori(kelas, ukuran):
    """Perbandingan waktu teoritis ukuran terbesar : terkecil."""
    n0, n1 = ukuran[0], ukuran[-1]
    if kelas in ("O(1)", "O(deg)"):
        return 1.0
    if kelas == "O(log n)":
        return math.log2(n1) / math.log2(n0)
    return n1 / n0          # O(n) dan O(V+E)


def kumpulkan(ukuran):
    random.seed(42)
    baris = []   # (struktur, operasi, kelas teori, satuan, [waktu per ukuran])

    def tambah(struktur, operasi, kelas, satuan, nilai):
        baris.append((struktur, operasi, kelas, satuan, nilai))

    hasil = {}
    def catat(kunci, nilai):
        hasil.setdefault(kunci, []).append(nilai)

    for n in ukuran:
        nim = [f"{i:07d}" for i in range(n)]
        mhs = [Mahasiswa(x, "x", "p", 1) for x in nim]
        acak = nim[:]
        random.shuffle(acak)
        mhs_acak = [Mahasiswa(x, "x", "p", 1) for x in acak]
        uji = random.sample(nim, K)
        akhir = nim[-K:]
        us = 1e6

        # ---- List ----
        def isi_list():
            d = DaftarData()
            for m in mhs: d.tambah(m)
            return d
        catat(("List", "insert (akhir)"), waktu_min(DaftarData, lambda d: [d.tambah(m) for m in mhs]) / n * us)
        catat(("List", "search (terburuk)"), waktu_min(isi_list, lambda d: [d.cari("nim", nim[-1]) for _ in range(K)]) / K * us)
        catat(("List", "delete (terburuk)"), waktu_min(isi_list, lambda d: [d.hapus("nim", x) for x in akhir[::-1]]) / K * us)

        # ---- Linked List ----
        def isi_ll():
            l = LinkedList()
            for x in nim: l.tambah_belakang(x)
            return l
        catat(("Linked List", "insert (belakang)"), waktu_min(LinkedList, lambda l: [l.tambah_belakang(x) for x in nim]) / n * us)
        catat(("Linked List", "search (terburuk)"), waktu_min(isi_ll, lambda l: [l.cari(nim[-1]) for _ in range(K)]) / K * us)
        catat(("Linked List", "delete (terburuk)"), waktu_min(isi_ll, lambda l: [l.hapus(x) for x in akhir[::-1]]) / K * us)

        # ---- Stack ----
        def isi_stack():
            s = Stack()
            for x in nim: s.push(x)
            return s
        catat(("Stack", "push"), waktu_min(Stack, lambda s: [s.push(x) for x in nim]) / n * us)
        catat(("Stack", "pop"), waktu_min(isi_stack, lambda s: [s.pop() for _ in range(n)]) / n * us)

        # ---- Queue ----
        def isi_queue():
            q = Queue()
            for x in nim: q.enqueue(x)
            return q
        catat(("Queue", "enqueue"), waktu_min(Queue, lambda q: [q.enqueue(x) for x in nim]) / n * us)
        catat(("Queue", "dequeue"), waktu_min(isi_queue, lambda q: [q.dequeue() for _ in range(n)]) / n * us)

        # ---- BST (data acak) ----
        def isi_bst(urut):
            t = BST()
            for m in urut: t.insert(m)
            return t
        catat(("BST (data acak)", "insert"), waktu_min(BST, lambda t: [t.insert(m) for m in mhs_acak]) / n * us)
        catat(("BST (data acak)", "search"), waktu_min(lambda: isi_bst(mhs_acak), lambda t: [t.search(x) for x in uji]) / K * us)
        catat(("BST (data acak)", "delete"), waktu_min(lambda: isi_bst(mhs_acak), lambda t: [t.delete(x) for x in uji]) / K * us)

        # ---- BST (data terurut = terburuk) ----
        catat(("BST (data terurut)", "insert"), waktu_min(BST, lambda t: [t.insert(m) for m in mhs], ulang=2) / n * us)
        catat(("BST (data terurut)", "search"), waktu_min(lambda: isi_bst(mhs), lambda t: [t.search(x) for x in uji], ulang=2) / K * us)
        catat(("BST (data terurut)", "delete"), waktu_min(lambda: isi_bst(mhs), lambda t: [t.delete(x) for x in uji], ulang=2) / K * us)

        # ---- Hash Table ----
        kode = [f"MK{i:06d}" for i in range(n)]
        kode_acak = kode[:]
        random.shuffle(kode_acak)
        uji_h = random.sample(kode, K)
        def isi_hash():
            h = HashTable()
            for x in kode_acak: h.insert(x, x)
            return h
        catat(("Hash Table", "insert (+resize)"), waktu_min(HashTable, lambda h: [h.insert(x, x) for x in kode_acak]) / n * us)
        catat(("Hash Table", "search"), waktu_min(isi_hash, lambda h: [h.search(x) for x in uji_h]) / K * us)
        catat(("Hash Table", "delete"), waktu_min(isi_hash, lambda h: [h.delete(x) for x in uji_h]) / K * us)

        # ---- Graph (V = n, E = 2n) ----
        # tiap simpul i punya sisi ke i-1 (agar seluruh graph terjangkau dari simpul terakhir)
        # dan satu sisi ke simpul acak sebelumnya; jadi V = n dan E sekitar 2n
        pasangan = [(i, j) for i in range(1, n) for j in (i - 1, random.randrange(i))]
        def bangun():
            g = Graph()
            for i in range(n): g.tambah_simpul(f"S{i}")
            for a, b in pasangan: g.tambah_sisi(f"S{a}", f"S{b}")
            return g
        banyak = n + len(pasangan)
        catat(("Graph", "insert simpul+sisi"), waktu_min(Graph, lambda g: (
            [g.tambah_simpul(f"S{i}") for i in range(n)], [g.tambah_sisi(f"S{a}", f"S{b}") for a, b in pasangan])) / banyak * us)
        g = bangun()
        sisi_uji = random.sample(pasangan, K)
        catat(("Graph", "delete sisi"), waktu_min(bangun, lambda x: [x.hapus_sisi(f"S{a}", f"S{b}") for a, b in sisi_uji], ulang=3) / K * us)
        simpul_uji = random.sample(range(n), 20)      # hapus simpul O(V+E): hanya 20 operasi agar cepat
        catat(("Graph", "delete simpul"), waktu_min(bangun, lambda x: [x.hapus_simpul(f"S{i}") for i in simpul_uji], ulang=3) / 20 * us)
        catat(("Graph", "BFS (seluruh graph)"), waktu_min(lambda: g, lambda x: x.bfs(f"S{n-1}")) * 1000)
        catat(("Graph", "DFS (seluruh graph)"), waktu_min(lambda: g, lambda x: x.dfs(f"S{n-1}")) * 1000)

    kelas = {
        ("List", "insert (akhir)"): "O(1)", ("List", "search (terburuk)"): "O(n)", ("List", "delete (terburuk)"): "O(n)",
        ("Linked List", "insert (belakang)"): "O(1)", ("Linked List", "search (terburuk)"): "O(n)", ("Linked List", "delete (terburuk)"): "O(n)",
        ("Stack", "push"): "O(1)", ("Stack", "pop"): "O(1)",
        ("Queue", "enqueue"): "O(1)", ("Queue", "dequeue"): "O(1)",
        ("BST (data acak)", "insert"): "O(log n)", ("BST (data acak)", "search"): "O(log n)", ("BST (data acak)", "delete"): "O(log n)",
        ("BST (data terurut)", "insert"): "O(n)", ("BST (data terurut)", "search"): "O(n)", ("BST (data terurut)", "delete"): "O(n)",
        ("Hash Table", "insert (+resize)"): "O(1)", ("Hash Table", "search"): "O(1)", ("Hash Table", "delete"): "O(1)",
        ("Graph", "insert simpul+sisi"): "O(1)", ("Graph", "delete sisi"): "O(deg)", ("Graph", "delete simpul"): "O(V+E)", ("Graph", "BFS (seluruh graph)"): "O(V+E)", ("Graph", "DFS (seluruh graph)"): "O(V+E)",
    }
    for kunci, nilai in hasil.items():
        satuan = "ms total" if "BFS" in kunci[1] or "DFS" in kunci[1] else "us/op"
        tambah(kunci[0], kunci[1], kelas[kunci], satuan, nilai)
    return baris


def jalankan(ukuran=(1000, 2000, 4000, 8000), simpan=False):
    ukuran = list(ukuran)
    baris = kumpulkan(ukuran)
    out = []
    out.append("Waktu rata-rata per operasi (us = mikrodetik; BFS/DFS = milidetik untuk seluruh graph)")
    out.append("Rasio ukur = waktu(n terbesar) / waktu(n terkecil); Rasio teori dihitung dari kelas Big-O.")
    out.append("")
    kepala = f"{'Struktur':<19}{'Operasi':<21}{'Teori':<10}{'Satuan':<9}" + \
             "".join(f"{'n=' + str(n):>10}" for n in ukuran) + f"{'Rasio ukur':>12}{'Rasio teori':>13}"
    out.append(kepala)
    out.append("-" * len(kepala))
    for struktur, operasi, kelas, satuan, nilai in baris:
        rasio = nilai[-1] / nilai[0] if nilai[0] > 0 else float("nan")
        out.append(f"{struktur:<19}{operasi:<21}{kelas:<10}{satuan:<9}" +
                   "".join(f"{v:>10.2f}" for v in nilai) + f"{rasio:>12.2f}{teori(kelas, ukuran):>13.2f}")
    teks = "\n".join(out)
    print(teks)
    if simpan:
        with open("hasil_benchmark.txt", "w", encoding="utf-8") as f:
            f.write(teks + "\n")
        print("\nHasil disimpan ke hasil_benchmark.txt")


if __name__ == "__main__":
    jalankan(simpan=True)
