class DaftarData:
    """Array/List: penyimpanan utama (mahasiswa, mata kuliah, dosen, KRS)."""

    def __init__(self):
        self.items = []

    def tambah(self, obj):            # O(1)
        self.items.append(obj)

    def sisip(self, index, obj):      # O(n) - data setelahnya bergeser
        if 0 <= index <= len(self.items):
            self.items.insert(index, obj)
            return True
        return False

    def ambil(self, index):           # O(1)
        if 0 <= index < len(self.items):
            return self.items[index]
        return None

    def cari(self, atribut, nilai):   # O(n) - pencarian linear
        for obj in self.items:
            if getattr(obj, atribut) == nilai:
                return obj
        return None

    def hapus(self, atribut, nilai):  # O(n)
        for i, obj in enumerate(self.items):
            if getattr(obj, atribut) == nilai:
                return self.items.pop(i)
        return None

    def hapus_semua(self, atribut, nilai):   # O(n) - hapus semua data yang cocok
        sisa = [o for o in self.items if getattr(o, atribut) != nilai]
        jumlah = len(self.items) - len(sisa)
        self.items = sisa
        return jumlah

    def ukuran(self):
        return len(self.items)

    def tampil(self):
        if not self.items:
            print("  (kosong)")
        for obj in self.items:
            print(" ", obj)
