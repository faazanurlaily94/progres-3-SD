class Stack:
    """Stack (LIFO). Dipakai untuk undo tambah/batal KRS."""

    def __init__(self):
        self.items = []

    def push(self, data):   # O(1)
        self.items.append(data)

    def pop(self):          # O(1)
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):         # O(1)
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def tampil(self):
        if self.is_empty():
            print("  (stack kosong)")
        for data in reversed(self.items):   # teratas ditampilkan dulu
            print("  ", data)
