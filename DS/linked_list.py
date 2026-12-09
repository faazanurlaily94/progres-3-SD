class NodeLL:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list (dengan head dan tail). Dipakai untuk riwayat KRS."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def tambah_belakang(self, data):  # O(1) karena ada tail
        node = NodeLL(data)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def tambah_depan(self, data):     # O(1)
        node = NodeLL(data)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def cari(self, data):             # O(n)
        cur = self.head
        while cur is not None:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def hapus(self, data):            # O(n)
        prev, cur = None, self.head
        while cur is not None:
            if cur.data == data:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def tampil(self):
        if self.head is None:
            print("  (riwayat kosong)")
            return
        cur, no = self.head, 1
        while cur is not None:
            print(f"  {no}. {cur.data}")
            cur, no = cur.next, no + 1
