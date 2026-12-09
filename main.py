from sistem import SistemAkademik


# ---------- helper input ----------
def masuk(prompt):
    """Input kode/ID: spasi pinggir dibuang dan otomatis HURUF BESAR (if101 = IF101)."""
    return input(prompt).strip().upper()


def masuk_teks(prompt):
    """Input teks bebas (nama, prodi, bidang): huruf sesuai yang diketik."""
    return input(prompt).strip()


def masuk_angka(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("Input tidak valid: harus berupa angka.")
        return None


def cetak_list(daftar):
    for m in daftar:
        print(" ", m)


# ---------- menu ----------
def menu_master(s):
    while True:
        print("\n--- DATA MASTER (List) ---")
        print("1. Tampil Mahasiswa (urutan input)\n2. Tampil Mata Kuliah (urutan input)\n3. Tampil Dosen")
        print("4. Tambah Dosen\n5. Cari Dosen by ID (beserta MK yang diampu)\n6. Hapus Dosen\n0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            s.daftar_mhs.tampil()
        elif pil == "2":
            s.daftar_mk.tampil()
        elif pil == "3":
            s.daftar_dosen.tampil()
        elif pil == "4":
            print(s.tambah_dosen(masuk("ID Dosen: "), masuk_teks("Nama: "), masuk_teks("Bidang keahlian: ")))
        elif pil == "5":
            id_dosen = masuk("ID Dosen: ")
            d = s.cari_dosen(id_dosen)
            if d is None:
                print("Dosen tidak ditemukan.")
            else:
                print(d)
                diampu = s.mk_diampu(id_dosen)
                print("  Mengampu:", ", ".join(mk.kode for mk in diampu) if diampu else "(belum mengampu MK)")
        elif pil == "6":
            print(s.hapus_dosen(masuk("ID Dosen: ")))
        elif pil == "0":
            break


def menu_mahasiswa(s):
    while True:
        print("\n--- MENU MAHASISWA (BST by NIM) ---")
        print("1. Tambah mahasiswa\n2. Cari mahasiswa by NIM\n3. Hapus mahasiswa")
        print("4. Preorder\n5. Inorder (urut NIM)\n6. Postorder\n7. Tampil bentuk tree\n0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            nim, nama, prodi = masuk("NIM (7 angka): "), masuk_teks("Nama: "), masuk_teks("Program studi: ")
            semester = masuk_angka("Semester (1-14): ")
            if semester is not None:
                print(s.tambah_mahasiswa(nim, nama, prodi, semester))
        elif pil == "2":
            m = s.cari_mahasiswa(masuk("NIM: "))
            print(m if m else "Mahasiswa tidak ditemukan.")
        elif pil == "3":
            print(s.hapus_mahasiswa(masuk("NIM: ")))
        elif pil == "4":
            cetak_list(s.bst_mhs.preorder())
        elif pil == "5":
            cetak_list(s.bst_mhs.inorder())
        elif pil == "6":
            cetak_list(s.bst_mhs.postorder())
        elif pil == "7":
            print("(kanan di atas, kiri di bawah, root paling kiri)")
            s.bst_mhs.tampil_tree()
            print("Tinggi tree:", s.bst_mhs.tinggi())
        elif pil == "0":
            break


def menu_mk(s):
    while True:
        print("\n--- MENU MATA KULIAH (Hash Table by Kode MK) ---")
        print("1. Tambah MK\n2. Cari MK by Kode\n3. Hapus MK\n4. Atur dosen pengampu")
        print("5. Tampil isi hash table\n6. Lihat load factor\n0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            kode, nama = masuk("Kode MK: "), masuk_teks("Nama MK: ")
            sks = masuk_angka("SKS (1-6): ")
            if sks is not None:
                id_dosen = masuk("ID Dosen pengampu (kosongkan jika belum ada): ")
                print(s.tambah_mk(kode, nama, sks, id_dosen))
        elif pil == "2":
            kode = masuk("Kode MK: ")
            info = s.info_mk(kode)
            print(f"{info} (bucket {s.hash_mk.hash(kode)})" if info else "Mata kuliah tidak ditemukan.")
        elif pil == "3":
            print(s.hapus_mk(masuk("Kode MK: ")))
        elif pil == "4":
            print(s.atur_pengampu(masuk("Kode MK: "), masuk("ID Dosen (ketik - untuk mengosongkan): ")))
        elif pil == "5":
            s.hash_mk.tampil_tabel()
        elif pil == "6":
            h = s.hash_mk
            print(f"jumlah={h.jumlah}, kapasitas={h.kapasitas}, load factor={h.load_factor():.2f} (batas {h.batas_load})")
        elif pil == "0":
            break


def menu_prasyarat(s):
    while True:
        print("\n--- MENU PRASYARAT MK (Graph berarah, tidak berbobot) ---")
        print("1. Tampil graph (adjacency list)\n2. Prasyarat suatu MK (BFS)\n3. Prasyarat suatu MK (DFS)")
        print("4. Cek kelayakan mahasiswa mengambil MK\n5. Tambah relasi prasyarat\n6. Hapus relasi prasyarat")
        print("7. Ilustrasi variasi graph\n0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            s.graph_prasyarat.tampil()
        elif pil in ("2", "3"):
            hasil = s.lihat_prasyarat(masuk("Kode MK: "), "bfs" if pil == "2" else "dfs")
            if hasil is None:
                print("Mata kuliah tidak ditemukan.")
            elif not hasil:
                print("MK ini tidak punya prasyarat.")
            else:
                print("Prasyarat:", " -> ".join(hasil))
        elif pil == "4":
            print(s.cek_kelayakan(masuk("NIM: "), masuk("Kode MK: "))[1])
        elif pil == "5":
            print(s.tambah_prasyarat(masuk("Kode MK: "), masuk("Kode MK prasyarat: ")))
        elif pil == "6":
            print(s.hapus_prasyarat(masuk("Kode MK: "), masuk("Kode MK prasyarat: ")))
        elif pil == "7":
            from graph_variasi import contoh_variasi
            contoh_variasi()
        elif pil == "0":
            break


def menu_krs(s):
    while True:
        print("\n--- MENU KRS ---")
        print("1. Tambah MK ke KRS\n2. Batalkan KRS\n3. Undo aksi terakhir (Stack)")
        print("4. Lihat riwayat KRS (Linked List)\n5. Lihat stack undo\n6. Lihat semua KRS\n7. Tandai KRS Lulus\n8. Lihat KRS satu mahasiswa\n0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            print(s.tambah_krs(masuk("NIM: "), masuk("Kode MK: ")))
        elif pil == "2":
            print(s.batal_krs(masuk("ID KRS: ")))
        elif pil == "3":
            print(s.undo())
        elif pil == "4":
            s.riwayat_krs.tampil()
        elif pil == "5":
            s.stack_undo.tampil()
        elif pil == "6":
            s.daftar_krs.tampil()
        elif pil == "7":
            print(s.tandai_lulus(masuk("ID KRS: ")))
        elif pil == "8":
            daftar = s.krs_mahasiswa(masuk("NIM: "))
            if daftar is None:
                print("Mahasiswa tidak ditemukan.")
            elif not daftar:
                print("Belum ada KRS.")
            else:
                for k in daftar:
                    mk = s.cari_mk(k.kode_mk)
                    print(f"  {k.id_krs} | {k.kode_mk} {mk.nama if mk else ''} | Smt {k.semester} | {k.status}")
        elif pil == "0":
            break


def menu_antrean(s):
    while True:
        print("\n--- MENU ANTREAN REGISTRASI (Queue) ---")
        print("1. Ambil antrean\n2. Layani antrean\n3. Lihat antrean\n0. Kembali")
        pil = input("Pilih: ").strip()
        if pil == "1":
            print(s.daftar_antrean(masuk("NIM: "), masuk("Layanan (ISI KRS / UBAH KRS / BATAL KRS): ")))
        elif pil == "2":
            print(s.layani_antrean())
        elif pil == "3":
            s.antrean.tampil()
        elif pil == "0":
            break


def menu_benchmark():
    import benchmark
    print("\nMengukur waktu (ukuran data 500, 1000, 2000). Mohon tunggu...")
    benchmark.jalankan([500, 1000, 2000])
    print("\nUntuk pengukuran lengkap jalankan: python benchmark.py")


def main():
    s = SistemAkademik()
    print("Catatan: kode/ID (NIM, Kode MK, dst.) otomatis dibaca HURUF BESAR, jadi 'if101' = 'IF101'.")
    while True:
        print("\n=== SISTEM AKADEMIK & REGISTRASI ===")
        print("1. Data Master (List)\n2. Mahasiswa (BST)\n3. Mata Kuliah (Hash Table)")
        print("4. Prasyarat MK (Graph)\n5. KRS (List, Linked List, Stack)\n6. Antrean Registrasi (Queue)")
        print("7. Benchmark Big-O\n0. Keluar")
        pil = input("Pilih: ").strip()
        if pil == "1":
            menu_master(s)
        elif pil == "2":
            menu_mahasiswa(s)
        elif pil == "3":
            menu_mk(s)
        elif pil == "4":
            menu_prasyarat(s)
        elif pil == "5":
            menu_krs(s)
        elif pil == "6":
            menu_antrean(s)
        elif pil == "7":
            menu_benchmark()
        elif pil == "0":
            print("Selesai.")
            break
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
