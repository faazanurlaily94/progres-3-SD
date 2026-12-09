class Dosen:
    """Data satu dosen. Key: id_dosen."""

    def __init__(self, id_dosen, nama, bidang):
        self.id_dosen = id_dosen
        self.nama = nama
        self.bidang = bidang

    def __str__(self):
        return f"{self.id_dosen} | {self.nama} | {self.bidang}"
