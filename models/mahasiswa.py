class Mahasiswa:
    """Data satu mahasiswa. Key: nim."""

    def __init__(self, nim, nama, prodi, semester):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.semester = semester

    def __str__(self):
        return f"{self.nim} | {self.nama} | {self.prodi} | Semester {self.semester}"
