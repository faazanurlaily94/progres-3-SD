class Queue:
    """Queue (FIFO). Dipakai untuk antrean layanan registrasi.
    Memakai indeks 'depan' agar dequeue O(1) (tidak menggeser data)."""

    def __init__(self):
        self.items = []
        self.depan = 0

    def enqueue(self, data):   # O(1)
        self.items.append(data)

    def dequeue(self):         # O(1) amortized
        if self.is_empty():
            return None
        data = self.items[self.depan]
        self.items[self.depan] = None
        self.depan += 1
        if self.depan > 16 and self.depan * 2 >= len(self.items):
            self.items = self.items[self.depan:]   # bersihkan ruang kosong
            self.depan = 0
        return data

    def front(self):           # O(1)
        if self.is_empty():
            return None
        return self.items[self.depan]

    def ada_jika(self, fungsi):    # O(n) - ada isi antrean yang memenuhi fungsi?
        for i in range(self.depan, len(self.items)):
            if fungsi(self.items[i]):
                return True
        return False

    def is_empty(self):
        return self.depan >= len(self.items)

    def size(self):
        return len(self.items) - self.depan

    def tampil(self):
        if self.is_empty():
            print("  (antrean kosong)")
        for i in range(self.depan, len(self.items)):
            print(f"  {i - self.depan + 1}. {self.items[i]}")
