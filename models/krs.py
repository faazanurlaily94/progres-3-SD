class KRS:
    """Data satu pengambilan mata kuliah. Status: Aktif / Batal / Lulus."""

    def __init__(self, id_krs, nim, kode_mk, semester, status="Aktif"):
        self.id_krs = id_krs
        self.nim = nim
        self.kode_mk = kode_mk
        self.semester = semester
        self.status = status

    def ubah_status(self, status_baru):
        self.status = status_baru

    def __str__(self):
        return f"{self.id_krs} | {self.nim} | {self.kode_mk} | Smt {self.semester} | {self.status}"
