from .stack import Stack


class NodeBST:
    def __init__(self, mhs):
        self.mhs = mhs          # objek Mahasiswa, key = mhs.nim
        self.left = None        # NIM lebih kecil
        self.right = None       # NIM lebih besar


class BST:
    """Binary Search Tree data mahasiswa dengan key NIM (dibandingkan sebagai string;
    sistem memastikan semua NIM 7 digit sehingga urutannya sama dengan urutan angka).
    Seluruh operasi dan traversal iteratif (memakai Stack buatan sendiri), sehingga aman
    untuk tree yang sangat dalam (tidak terkena batas rekursi Python)."""

    def __init__(self):
        self.root = None
        self.size = 0

    # ---------- insert ----------
    def insert(self, mhs):                      # rata-rata O(log n), terburuk O(n)
        node = NodeBST(mhs)
        if self.root is None:
            self.root = node
            self.size += 1
            return True
        cur = self.root
        while True:
            if mhs.nim == cur.mhs.nim:
                return False                    # NIM kembar ditolak
            if mhs.nim < cur.mhs.nim:
                if cur.left is None:
                    cur.left = node
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    break
                cur = cur.right
        self.size += 1
        return True

    # ---------- search ----------
    def search(self, nim):                      # rata-rata O(log n), terburuk O(n)
        cur = self.root
        while cur is not None:
            if nim == cur.mhs.nim:
                return cur.mhs
            cur = cur.left if nim < cur.mhs.nim else cur.right
        return None

    # ---------- delete ----------
    def delete(self, nim):                      # rata-rata O(log n), terburuk O(n)
        parent, cur = None, self.root
        while cur is not None and cur.mhs.nim != nim:
            parent = cur
            cur = cur.left if nim < cur.mhs.nim else cur.right
        if cur is None:
            return None                         # tidak ditemukan
        terhapus = cur.mhs

        if cur.left is not None and cur.right is not None:
            # Kasus 3: dua anak -> ganti dengan successor (terkecil di subtree kanan)
            sp, s = cur, cur.right
            while s.left is not None:
                sp, s = s, s.left
            cur.mhs = s.mhs
            if sp.left is s:
                sp.left = s.right
            else:
                sp.right = s.right
        else:
            # Kasus 1 (daun) dan 2 (satu anak)
            anak = cur.left if cur.left is not None else cur.right
            if parent is None:
                self.root = anak
            elif parent.left is cur:
                parent.left = anak
            else:
                parent.right = anak
        self.size -= 1
        return terhapus

    # ---------- traversal (iteratif; hasil berupa list Mahasiswa) ----------
    def preorder(self):                         # Root - Kiri - Kanan
        hasil, tumpuk = [], Stack()
        if self.root is not None:
            tumpuk.push(self.root)
        while not tumpuk.is_empty():
            n = tumpuk.pop()
            hasil.append(n.mhs)
            if n.right is not None:
                tumpuk.push(n.right)
            if n.left is not None:
                tumpuk.push(n.left)
        return hasil

    def inorder(self):                          # Kiri - Root - Kanan (urut NIM)
        hasil, tumpuk, cur = [], Stack(), self.root
        while cur is not None or not tumpuk.is_empty():
            while cur is not None:
                tumpuk.push(cur)
                cur = cur.left
            n = tumpuk.pop()
            hasil.append(n.mhs)
            cur = n.right
        return hasil

    def postorder(self):                        # Kiri - Kanan - Root
        urutan, tumpuk = [], Stack()            # Root-Kanan-Kiri, lalu dibalik
        if self.root is not None:
            tumpuk.push(self.root)
        while not tumpuk.is_empty():
            n = tumpuk.pop()
            urutan.append(n.mhs)
            if n.left is not None:
                tumpuk.push(n.left)
            if n.right is not None:
                tumpuk.push(n.right)
        return urutan[::-1]

    # ---------- bentuk tree ----------
    def tinggi(self):
        tinggi, tumpuk = 0, Stack()
        if self.root is not None:
            tumpuk.push((self.root, 1))
        while not tumpuk.is_empty():
            n, level = tumpuk.pop()
            tinggi = max(tinggi, level)
            if n.left is not None:
                tumpuk.push((n.left, level + 1))
            if n.right is not None:
                tumpuk.push((n.right, level + 1))
        return tinggi

    def tampil_tree(self):
        """Tree diputar 90 derajat: kanan di atas, kiri di bawah, root paling kiri."""
        if self.root is None:
            print("  (tree kosong)")
            return
        tumpuk, cur, level = Stack(), self.root, 0
        while cur is not None or not tumpuk.is_empty():
            while cur is not None:
                tumpuk.push((cur, level))
                cur = cur.right
                level += 1
            n, lv = tumpuk.pop()
            print("      " * lv + n.mhs.nim)
            cur, level = n.left, lv + 1
