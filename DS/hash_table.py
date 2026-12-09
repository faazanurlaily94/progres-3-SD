class HashTable:
    """Hash Table buatan sendiri (tanpa dict/set bawaan).
    Key: Kode MK. Collision ditangani dengan chaining (tiap bucket berisi list pasangan)."""

    def __init__(self, kapasitas=7, batas_load=0.75):
        self.kapasitas = kapasitas
        self.batas_load = batas_load
        self.jumlah = 0
        self.table = [[] for _ in range(kapasitas)]

    # ---------- fungsi hash ----------
    def hash(self, kode):
        """Polinomial: nilai = (nilai * 37 + kode_ascii_huruf) untuk tiap huruf
        (dijaga tetap kecil dengan mod 1000003), lalu nilai mod kapasitas = indeks bucket."""
        nilai = 0
        for huruf in kode:
            nilai = (nilai * 37 + ord(huruf)) % 1000003
        return nilai % self.kapasitas

    # ---------- insert ----------
    def insert(self, kode, mk):                 # rata-rata O(1)
        bucket = self.table[self.hash(kode)]
        for pasangan in bucket:
            if pasangan[0] == kode:
                return False                    # kode kembar ditolak
        bucket.append((kode, mk))               # collision -> ditambah ke rantai bucket
        self.jumlah += 1
        if self.load_factor() > self.batas_load:
            self.resize()
        return True

    # ---------- search ----------
    def search(self, kode):                     # rata-rata O(1), terburuk O(n)
        for pasangan in self.table[self.hash(kode)]:
            if pasangan[0] == kode:
                return pasangan[1]
        return None

    # ---------- delete ----------
    def delete(self, kode):                     # rata-rata O(1), terburuk O(n)
        bucket = self.table[self.hash(kode)]
        for i, pasangan in enumerate(bucket):
            if pasangan[0] == kode:
                bucket.pop(i)
                self.jumlah -= 1
                return pasangan[1]
        return None

    # ---------- load factor & resize ----------
    def load_factor(self):
        return self.jumlah / self.kapasitas

    def resize(self):                           # O(n)
        lama = self.table
        self.kapasitas *= 2
        self.table = [[] for _ in range(self.kapasitas)]
        for bucket in lama:
            for kode, mk in bucket:             # hash ulang dengan kapasitas baru
                self.table[self.hash(kode)].append((kode, mk))

    # ---------- tampilan ----------
    def tampil_tabel(self):
        for i, bucket in enumerate(self.table):
            isi = " -> ".join(kode for kode, _ in bucket) if bucket else "(kosong)"
            tanda = f"   <-- COLLISION ({len(bucket)} data)" if len(bucket) > 1 else ""
            print(f"  [{i:2d}] {isi}{tanda}")
        print(f"  jumlah={self.jumlah}, kapasitas={self.kapasitas}, "
              f"load factor={self.load_factor():.2f}")
