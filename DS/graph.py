from .hash_table import HashTable
from .antrean import Queue
from .stack import Stack


class Graph:
    """Graph dengan adjacency list.
    - berarah  : True  -> sisi satu arah (A -> B); False -> dua arah (A - B)
    - berbobot : True  -> tiap sisi punya bobot; False -> bobot dianggap 1
    Simpul disimpan dalam list; nama simpul (kode MK) dipetakan ke indeks
    memakai HashTable buatan sendiri."""

    def __init__(self, berarah=True, berbobot=False):
        self.berarah = berarah
        self.berbobot = berbobot
        self.simpul = []              # indeks -> nama simpul
        self.adj = []                 # indeks -> list of (indeks_tujuan, bobot)
        self.indeks = HashTable()     # nama simpul -> indeks
        self.jumlah_sisi = 0

    def ada(self, nama):
        return self.indeks.search(nama) is not None

    def tambah_simpul(self, nama):                     # O(1) rata-rata
        if self.ada(nama):
            return False
        self.indeks.insert(nama, len(self.simpul))
        self.simpul.append(nama)
        self.adj.append([])
        return True

    def tambah_sisi(self, asal, tujuan, bobot=1):      # O(derajat simpul asal)
        a = self.indeks.search(asal)
        b = self.indeks.search(tujuan)
        if a is None or b is None or a == b:
            return False
        for t, _ in self.adj[a]:
            if t == b:
                return False                           # sisi sudah ada
        self.adj[a].append((b, bobot))
        if not self.berarah:
            self.adj[b].append((a, bobot))             # tidak berarah: sisi dua arah
        self.jumlah_sisi += 1
        return True

    def bobot(self, asal, tujuan):
        a, b = self.indeks.search(asal), self.indeks.search(tujuan)
        if a is None or b is None:
            return None
        for t, w in self.adj[a]:
            if t == b:
                return w
        return None

    def tetangga_masuk(self, nama):                    # O(V + E)
        """Nama simpul yang memiliki sisi menuju simpul ini."""
        i = self.indeks.search(nama)
        hasil = []
        if i is None:
            return hasil
        for u, daftar in enumerate(self.adj):
            for t, _ in daftar:
                if t == i:
                    hasil.append(self.simpul[u])
        return hasil

    def _buang(self, a, b):
        for k, (t, _) in enumerate(self.adj[a]):
            if t == b:
                self.adj[a].pop(k)
                return True
        return False

    def hapus_sisi(self, asal, tujuan):                # O(derajat)
        a, b = self.indeks.search(asal), self.indeks.search(tujuan)
        if a is None or b is None or not self._buang(a, b):
            return False
        if not self.berarah:
            self._buang(b, a)
        self.jumlah_sisi -= 1
        return True

    def hapus_simpul(self, nama):                      # O(V + E)
        i = self.indeks.search(nama)
        if i is None:
            return False
        if self.berarah:
            masuk = sum(1 for u, d in enumerate(self.adj) if u != i for t, _ in d if t == i)
            self.jumlah_sisi -= len(self.adj[i]) + masuk
        else:
            self.jumlah_sisi -= len(self.adj[i])
        del self.simpul[i]
        del self.adj[i]
        for u in range(len(self.adj)):                 # buang sisi ke simpul i, geser indeks
            self.adj[u] = [(t - 1 if t > i else t, w) for t, w in self.adj[u] if t != i]
        self.indeks = HashTable()                      # susun ulang pemetaan nama -> indeks
        for idx, nm in enumerate(self.simpul):
            self.indeks.insert(nm, idx)
        return True

    # ---------- BFS: memakai Queue ----------
    def bfs(self, awal):                               # O(V + E)
        mulai = self.indeks.search(awal)
        if mulai is None:
            return []
        dikunjungi = [False] * len(self.simpul)
        antre = Queue()
        antre.enqueue(mulai)
        dikunjungi[mulai] = True
        hasil = []
        while not antre.is_empty():
            u = antre.dequeue()
            hasil.append(self.simpul[u])
            for v, _ in self.adj[u]:
                if not dikunjungi[v]:
                    dikunjungi[v] = True
                    antre.enqueue(v)
        return hasil

    # ---------- DFS: memakai Stack ----------
    def dfs(self, awal):                               # O(V + E)
        mulai = self.indeks.search(awal)
        if mulai is None:
            return []
        dikunjungi = [False] * len(self.simpul)
        tumpuk = Stack()
        tumpuk.push(mulai)
        hasil = []
        while not tumpuk.is_empty():
            u = tumpuk.pop()
            if dikunjungi[u]:
                continue
            dikunjungi[u] = True
            hasil.append(self.simpul[u])
            for v, _ in reversed(self.adj[u]):         # dibalik agar urutan sama dengan DFS rekursif
                if not dikunjungi[v]:
                    tumpuk.push(v)
        return hasil

    def tampil(self):
        jenis = ("berarah" if self.berarah else "tidak berarah") + ", " + \
                ("berbobot" if self.berbobot else "tidak berbobot")
        print(f"  Graph {jenis} | simpul={len(self.simpul)} | sisi={self.jumlah_sisi}")
        for i, nama in enumerate(self.simpul):
            if self.adj[i]:
                if self.berbobot:
                    isi = ", ".join(f"{self.simpul[t]}({w})" for t, w in self.adj[i])
                else:
                    isi = ", ".join(self.simpul[t] for t, _ in self.adj[i])
            else:
                isi = "(tidak ada)"
            print(f"  {nama} -> {isi}")
