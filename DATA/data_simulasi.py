"""Data simulasi (bukan data asli).
Urutan mahasiswa sengaja tidak terurut agar BST berbentuk seimbang pada demo."""
from models import Mahasiswa, MataKuliah, Dosen

MAHASISWA = [
    Mahasiswa("2401005", "Eko Wijaya", "Sistem Informasi", 5),
    Mahasiswa("2401003", "Citra Dewi", "Sistem Informasi", 3),
    Mahasiswa("2401008", "Hana Putri", "Informatika", 3),
    Mahasiswa("2401002", "Budi Santoso", "Informatika", 3),
    Mahasiswa("2401004", "Dina Lestari", "Informatika", 5),
    Mahasiswa("2401007", "Gita Anjani", "Sistem Informasi", 5),
    Mahasiswa("2401009", "Indra Kusuma", "Informatika", 1),
    Mahasiswa("2401001", "Andi Pratama", "Informatika", 3),
    Mahasiswa("2401006", "Fajar Nugroho", "Informatika", 5),
    Mahasiswa("2401010", "Joko Susilo", "Sistem Informasi", 1),
]

MATA_KULIAH = [
    MataKuliah("IF101", "Algoritma dan Pemrograman", 3, "D001"),
    MataKuliah("IF102", "Matematika Diskrit", 3, "D001"),
    MataKuliah("IF201", "Struktur Data", 4, "D001"),
    MataKuliah("IF202", "Basis Data", 3, "D002"),
    MataKuliah("IF301", "Analisis Algoritma", 3, "D001"),
    MataKuliah("IF302", "Kecerdasan Buatan", 3, "D003"),
    MataKuliah("IF203", "Jaringan Komputer", 3, "D002"),
    MataKuliah("IF204", "Sistem Operasi", 3, "D002"),
    MataKuliah("IF303", "Rekayasa Perangkat Lunak", 3, "D003"),
    MataKuliah("IF401", "Proyek Akhir", 4, "D003"),
]

DOSEN = [
    Dosen("D001", "Dr. Rahmat", "Algoritma"),
    Dosen("D002", "Ir. Sari", "Basis Data"),
    Dosen("D003", "Dr. Hendra", "Kecerdasan Buatan"),
]

# Relasi prasyarat: (kode MK, kode MK prasyarat). Arah sisi: MK -> prasyaratnya.
PRASYARAT = [
    ("IF201", "IF101"), ("IF201", "IF102"),
    ("IF202", "IF101"),
    ("IF203", "IF101"),
    ("IF204", "IF201"),
    ("IF301", "IF201"),
    ("IF302", "IF201"), ("IF302", "IF202"),
    ("IF303", "IF202"), ("IF303", "IF203"),
    ("IF401", "IF301"), ("IF401", "IF302"), ("IF401", "IF303"),
]

# Riwayat kelulusan simulasi: (NIM, kode MK, semester saat diambil)
RIWAYAT_LULUS = [
    ("2401001", "IF101", 1), ("2401001", "IF102", 1),
    ("2401002", "IF101", 1),
    ("2401004", "IF101", 1), ("2401004", "IF102", 1), ("2401004", "IF201", 3),
    ("2401004", "IF202", 3), ("2401004", "IF203", 3),
    ("2401005", "IF101", 1), ("2401005", "IF102", 1), ("2401005", "IF201", 3),
]
