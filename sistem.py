import copy
from datetime import datetime
from models import Mahasiswa, MataKuliah, Dosen, KRS
from DS import DaftarData, LinkedList, Stack, Queue, BST, HashTable, Graph
from DATA.data_simulasi import MAHASISWA, MATA_KULIAH, DOSEN, PRASYARAT, RIWAYAT_LULUS

PANJANG_NIM = 7                          # NIM = 7 angka (ubah di sini jika format berbeda)
SEMESTER_MIN, SEMESTER_MAX = 1, 14
SKS_MIN, SKS_MAX = 1, 6
LAYANAN = ("Isi KRS", "Ubah KRS", "Batal KRS")


def _kode(x):
    """Kode/ID: buang spasi pinggir lalu ubah ke HURUF BESAR, jadi 'if201' = 'IF201'."""
    return str(x).strip().upper()


def _teks(x):
    """Teks bebas (nama, prodi, bidang): rapikan spasi."""
    return " ".join(str(x).split())


def _angka_valid(x, lo, hi):
    return isinstance(x, int) and not isinstance(x, bool) and lo <= x <= hi


class SistemAkademik:
    """Kelas pengendali: menghubungkan semua struktur data ke fitur aplikasi.
    Semua input kode (NIM, Kode MK, ID KRS, ID Dosen) otomatis diubah ke huruf besar."""

    def __init__(self):
        self.daftar_mhs = DaftarData()          # List        : penyimpanan mahasiswa
        self.daftar_mk = DaftarData()           # List        : penyimpanan MK
        self.daftar_dosen = DaftarData()        # List        : penyimpanan dosen
        self.daftar_krs = DaftarData()          # List        : data KRS
        self.bst_mhs = BST()                    # BST         : indeks mahasiswa by NIM
        self.hash_mk = HashTable(kapasitas=7)   # Hash Table  : indeks MK by Kode MK
        self.riwayat_krs = LinkedList()         # Linked List : riwayat perubahan KRS
        self.stack_undo = Stack()               # Stack       : undo tambah/batal KRS
        self.antrean = Queue()                  # Queue       : antrean registrasi
        self.graph_prasyarat = Graph(berarah=True, berbobot=False)  # Graph: prasyarat MK
        self.counter_krs = 0

        # Objek data simulasi disalin agar tiap SistemAkademik punya data sendiri
        # (perubahan pada satu instance tidak bocor ke instance lain).
        for m in MAHASISWA:
            m = copy.copy(m)
            self.daftar_mhs.tambah(m)
            self.bst_mhs.insert(m)
        for mk in MATA_KULIAH:
            mk = copy.copy(mk)
            self.daftar_mk.tambah(mk)
            self.hash_mk.insert(mk.kode, mk)
            self.graph_prasyarat.tambah_simpul(mk.kode)
        for d in DOSEN:
            self.daftar_dosen.tambah(copy.copy(d))
        for kode, pra in PRASYARAT:
            self.graph_prasyarat.tambah_sisi(kode, pra)
        for i, (nim, kode, smt) in enumerate(RIWAYAT_LULUS, 1):
            self.daftar_krs.tambah(KRS(f"H{i:03d}", nim, kode, smt, "Lulus"))

    # ---------- mahasiswa (BST) ----------
    def cari_mahasiswa(self, nim):
        return self.bst_mhs.search(_kode(nim))

    def tambah_mahasiswa(self, nim, nama, prodi, semester):
        nim, nama, prodi = _kode(nim), _teks(nama), _teks(prodi)
        if not (nim.isascii() and nim.isdigit() and len(nim) == PANJANG_NIM):
            return f"NIM harus berupa {PANJANG_NIM} angka."
        if not nama:
            return "Nama tidak boleh kosong."
        if not prodi:
            return "Program studi tidak boleh kosong."
        if not _angka_valid(semester, SEMESTER_MIN, SEMESTER_MAX):
            return f"Semester harus angka {SEMESTER_MIN} sampai {SEMESTER_MAX}."
        if self.bst_mhs.search(nim) is not None:
            return "NIM sudah terdaftar."
        mhs = Mahasiswa(nim, nama, prodi, semester)
        self.daftar_mhs.tambah(mhs)
        self.bst_mhs.insert(mhs)
        return f"Mahasiswa ditambahkan: {mhs}"

    def hapus_mahasiswa(self, nim):
        nim = _kode(nim)
        if self.bst_mhs.search(nim) is None:
            return "Mahasiswa tidak ditemukan."
        for k in self.daftar_krs.items:
            if k.nim == nim and k.status == "Aktif":
                return "Tidak bisa dihapus: masih punya KRS Aktif."
        if self.antrean.ada_jika(lambda d: d[0] == nim):
            return "Tidak bisa dihapus: mahasiswa masih berada dalam antrean registrasi."
        mhs = self.bst_mhs.delete(nim)
        self.daftar_mhs.hapus("nim", nim)
        n = self.daftar_krs.hapus_semua("nim", nim)      # riwayat Lulus/Batal ikut dihapus
        tambahan = f" ({n} catatan KRS/riwayat Lulus ikut dihapus)" if n else ""
        return f"Mahasiswa dihapus: {mhs}{tambahan}"

    # ---------- mata kuliah (Hash Table) ----------
    def cari_mk(self, kode):
        return self.hash_mk.search(_kode(kode))

    def info_mk(self, kode):
        mk = self.cari_mk(kode)
        if mk is None:
            return None
        dosen = self.daftar_dosen.cari("id_dosen", mk.id_dosen)
        return f"{mk} ({dosen.nama if dosen else 'belum ada pengampu'})"

    def tambah_mk(self, kode, nama, sks, id_dosen="-"):
        kode, nama = _kode(kode), _teks(nama)
        id_dosen = _kode(id_dosen) or "-"
        if not (kode.isascii() and kode.isalnum()):
            return "Kode MK hanya boleh huruf/angka tanpa spasi."
        if not nama:
            return "Nama MK tidak boleh kosong."
        if not _angka_valid(sks, SKS_MIN, SKS_MAX):
            return f"SKS harus angka {SKS_MIN} sampai {SKS_MAX}."
        if self.hash_mk.search(kode) is not None:
            return "Kode MK sudah terdaftar."
        if id_dosen != "-" and self.daftar_dosen.cari("id_dosen", id_dosen) is None:
            return "Dosen pengampu tidak ditemukan."
        mk = MataKuliah(kode, nama, sks, id_dosen)
        self.daftar_mk.tambah(mk)
        self.hash_mk.insert(kode, mk)
        self.graph_prasyarat.tambah_simpul(kode)
        return f"MK ditambahkan: {mk}"

    def hapus_mk(self, kode):
        kode = _kode(kode)
        if self.hash_mk.search(kode) is None:
            return "Mata kuliah tidak ditemukan."
        for k in self.daftar_krs.items:
            if k.kode_mk == kode and k.status == "Aktif":
                return "Tidak bisa dihapus: MK masih dipakai KRS Aktif."
        if self.daftar_krs.cari("kode_mk", kode) is not None:
            return "Tidak bisa dihapus: MK sudah punya riwayat KRS (Lulus/Batal)."
        pemakai = self.graph_prasyarat.tetangga_masuk(kode)
        if pemakai:
            return "Tidak bisa dihapus: MK menjadi prasyarat bagi " + ", ".join(pemakai)
        self.graph_prasyarat.hapus_simpul(kode)        # sisi prasyarat milik MK ini ikut dihapus
        mk = self.hash_mk.delete(kode)
        self.daftar_mk.hapus("kode", kode)
        return f"MK dihapus: {mk}"

    def atur_pengampu(self, kode_mk, id_dosen):
        """Menetapkan dosen pengampu. Isi '-' untuk mengosongkan pengampu."""
        mk = self.cari_mk(kode_mk)
        id_dosen = _kode(id_dosen)
        if mk is None:
            return "Mata kuliah tidak ditemukan."
        if id_dosen == "-":
            mk.id_dosen = "-"
            return f"Pengampu {mk.kode} dikosongkan"
        dosen = self.cari_dosen(id_dosen)
        if dosen is None:
            return "Dosen tidak ditemukan."
        mk.id_dosen = dosen.id_dosen
        return f"Pengampu {mk.kode} diatur ke {dosen.nama}"

    # ---------- dosen (List) ----------
    def cari_dosen(self, id_dosen):
        return self.daftar_dosen.cari("id_dosen", _kode(id_dosen))

    def tambah_dosen(self, id_dosen, nama, bidang):
        id_dosen, nama, bidang = _kode(id_dosen), _teks(nama), _teks(bidang)
        if not (id_dosen.isascii() and id_dosen.isalnum()):
            return "ID dosen hanya boleh huruf/angka tanpa spasi."
        if not nama or not bidang:
            return "Nama dan bidang keahlian tidak boleh kosong."
        if self.cari_dosen(id_dosen) is not None:
            return "ID dosen sudah terdaftar."
        d = Dosen(id_dosen, nama, bidang)
        self.daftar_dosen.tambah(d)
        return f"Dosen ditambahkan: {d}"

    def mk_diampu(self, id_dosen):
        id_dosen = _kode(id_dosen)
        if self.cari_dosen(id_dosen) is None:
            return None
        return [mk for mk in self.daftar_mk.items if mk.id_dosen == id_dosen]

    def hapus_dosen(self, id_dosen):
        id_dosen = _kode(id_dosen)
        if self.cari_dosen(id_dosen) is None:
            return "Dosen tidak ditemukan."
        diampu = self.mk_diampu(id_dosen)
        if diampu:
            return "Tidak bisa dihapus: masih mengampu " + ", ".join(mk.kode for mk in diampu)
        d = self.daftar_dosen.hapus("id_dosen", id_dosen)
        return f"Dosen dihapus: {d}"

    # ---------- prasyarat (Graph) ----------
    def _sudah_lulus(self, nim, kode_mk):
        for k in self.daftar_krs.items:
            if k.nim == nim and k.kode_mk == kode_mk and k.status == "Lulus":
                return True
        return False

    def lihat_prasyarat(self, kode_mk, metode="bfs"):
        """Semua prasyarat (langsung dan tidak langsung) hasil penelusuran graph."""
        kode_mk = _kode(kode_mk)
        if self.hash_mk.search(kode_mk) is None:
            return None
        hasil = self.graph_prasyarat.bfs(kode_mk) if metode == "bfs" \
            else self.graph_prasyarat.dfs(kode_mk)
        return hasil[1:]                        # buang MK itu sendiri

    def prasyarat_belum(self, nim, kode_mk):
        semua = self.graph_prasyarat.bfs(_kode(kode_mk))[1:]
        return [k for k in semua if not self._sudah_lulus(_kode(nim), k)]

    def cek_kelayakan(self, nim, kode_mk):
        """Return (layak, pesan)."""
        nim, kode_mk = _kode(nim), _kode(kode_mk)
        if self.bst_mhs.search(nim) is None:
            return False, "Mahasiswa tidak ditemukan."
        if self.hash_mk.search(kode_mk) is None:
            return False, "Mata kuliah tidak ditemukan."
        if self._sudah_lulus(nim, kode_mk):
            return False, "MK ini sudah pernah Lulus."
        for k in self.daftar_krs.items:
            if k.nim == nim and k.kode_mk == kode_mk and k.status == "Aktif":
                return False, "MK ini sudah ada di KRS aktif mahasiswa."
        belum = self.prasyarat_belum(nim, kode_mk)
        if belum:
            return False, "Prasyarat belum terpenuhi: " + ", ".join(belum)
        return True, f"Layak: semua prasyarat {kode_mk} sudah Lulus."

    def tambah_prasyarat(self, kode_mk, kode_pra):
        kode_mk, kode_pra = _kode(kode_mk), _kode(kode_pra)
        if self.hash_mk.search(kode_mk) is None or self.hash_mk.search(kode_pra) is None:
            return "Kode MK tidak ditemukan."
        if kode_mk == kode_pra:
            return "MK tidak boleh menjadi prasyarat dirinya sendiri."
        if kode_mk in self.graph_prasyarat.bfs(kode_pra):
            return "Ditolak: relasi ini membentuk siklus prasyarat."
        if not self.graph_prasyarat.tambah_sisi(kode_mk, kode_pra):
            return "Relasi prasyarat sudah ada."
        return f"Prasyarat ditambahkan: {kode_mk} membutuhkan {kode_pra}"

    def hapus_prasyarat(self, kode_mk, kode_pra):
        kode_mk, kode_pra = _kode(kode_mk), _kode(kode_pra)
        if not self.graph_prasyarat.hapus_sisi(kode_mk, kode_pra):
            return "Relasi prasyarat tidak ditemukan."
        return f"Prasyarat dihapus: {kode_mk} tidak lagi membutuhkan {kode_pra}"

    # ---------- helper ----------
    def _catat_riwayat(self, aksi, krs):
        waktu = datetime.now().strftime("%H:%M:%S")
        self.riwayat_krs.tambah_belakang(
            f"[{waktu}] {aksi} | {krs.id_krs} | {krs.nim} | {krs.kode_mk}")

    # ---------- fitur KRS ----------
    def tambah_krs(self, nim, kode_mk):
        nim, kode_mk = _kode(nim), _kode(kode_mk)
        layak, pesan = self.cek_kelayakan(nim, kode_mk)   # BST + Hash Table + Graph
        if not layak:
            return pesan
        mhs = self.bst_mhs.search(nim)
        self.counter_krs += 1
        krs = KRS(f"KRS{self.counter_krs:03d}", nim, kode_mk, mhs.semester, "Aktif")
        self.daftar_krs.tambah(krs)
        self._catat_riwayat("TAMBAH", krs)
        self.stack_undo.push(("TAMBAH", krs.id_krs))
        return f"Berhasil: {krs}"

    def batal_krs(self, id_krs):
        krs = self.daftar_krs.cari("id_krs", _kode(id_krs))
        if krs is None:
            return "KRS tidak ditemukan."
        if krs.status != "Aktif":
            return "Hanya KRS berstatus Aktif yang bisa dibatalkan."
        krs.ubah_status("Batal")
        self._catat_riwayat("BATAL", krs)
        self.stack_undo.push(("BATAL", krs.id_krs))
        return f"Dibatalkan: {krs}"

    def tandai_lulus(self, id_krs):
        """KRS Aktif menjadi Lulus; setelah itu MK ini dihitung sebagai prasyarat terpenuhi."""
        krs = self.daftar_krs.cari("id_krs", _kode(id_krs))
        if krs is None:
            return "KRS tidak ditemukan."
        if krs.status != "Aktif":
            return "Hanya KRS berstatus Aktif yang bisa ditandai Lulus."
        krs.ubah_status("Lulus")
        self._catat_riwayat("LULUS", krs)
        self.stack_undo.push(("LULUS", krs.id_krs))
        return f"Ditandai Lulus: {krs}"

    def krs_mahasiswa(self, nim):
        """Semua KRS (Aktif, Batal, Lulus) milik satu mahasiswa; None jika mahasiswa tidak ada."""
        nim = _kode(nim)
        if self.bst_mhs.search(nim) is None:
            return None
        return [k for k in self.daftar_krs.items if k.nim == nim]

    def undo(self):
        aksi = self.stack_undo.pop()
        if aksi is None:
            return "Tidak ada aksi untuk di-undo."
        jenis, id_krs = aksi
        krs = self.daftar_krs.cari("id_krs", id_krs)
        if krs is None:
            return "Undo gagal: data KRS sudah tidak ada (mahasiswa atau MK dihapus)."
        status_sekarang = {"TAMBAH": "Aktif", "BATAL": "Batal", "LULUS": "Lulus"}[jenis]
        if krs.status != status_sekarang:
            return "Undo gagal: status KRS sudah berubah."
        if jenis == "BATAL" and (self.bst_mhs.search(krs.nim) is None
                                 or self.hash_mk.search(krs.kode_mk) is None):
            return "Undo gagal: mahasiswa atau mata kuliah sudah dihapus."
        krs.ubah_status("Batal" if jenis == "TAMBAH" else "Aktif")
        self._catat_riwayat("UNDO-" + jenis, krs)
        return f"Undo {jenis} berhasil: {krs}"

    # ---------- fitur antrean ----------
    def daftar_antrean(self, nim, layanan):
        nim = _kode(nim)
        resmi = [x for x in LAYANAN if x.upper() == _teks(layanan).upper()]
        if not resmi:
            return "Layanan tidak dikenal. Pilihan: " + ", ".join(LAYANAN)
        if self.bst_mhs.search(nim) is None:
            return "Mahasiswa tidak ditemukan."
        if self.antrean.ada_jika(lambda d: d == (nim, resmi[0])):
            return "Mahasiswa sudah berada dalam antrean untuk layanan itu."
        self.antrean.enqueue((nim, resmi[0]))
        return f"{nim} masuk antrean ({resmi[0]}). Posisi: {self.antrean.size()}"

    def layani_antrean(self):
        data = self.antrean.dequeue()
        if data is None:
            return "Antrean kosong."
        return f"Melayani {data[0]} - {data[1]}"
