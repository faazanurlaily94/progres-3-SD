class MataKuliah:
    """Data satu mata kuliah. Key: kode. id_dosen = dosen pengampu ('-' jika belum ada)."""

    def __init__(self, kode, nama, sks, id_dosen="-"):
        self.kode = kode
        self.nama = nama
        self.sks = sks
        self.id_dosen = id_dosen

    def __str__(self):
        return f"{self.kode} | {self.nama} | {self.sks} SKS | Dosen: {self.id_dosen}"
