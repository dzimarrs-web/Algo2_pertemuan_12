# Dzimar Hadiyan Rashif
# 5520101225003
# Sistem Nilai Mahasiswa
# praktikum

def tampilkan_menu():
    print("\n=== SISTEM NILAI MAHASISWA ===")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Cari Data")
    print("4. Hapus Data")
    print("5. Hitung Rata-rata")
    print("6. Keluar")

def tambah_data(data):
    try:
        jumlah = int(input("Jumlah mahasiswa: "))

        for i in range(jumlah):
            print("\nData Mahasiswa ke-", i + 1)

            nim = input("Masukkan NIM: ")

            if nim in data:
                print("NIM sudah ada, data tidak dapat ditambahkan.")
                continue

            try:
                nilai = float(input("Masukkan nilai: "))
                data[nim] = nilai
                print("Data berhasil ditambahkan.")
            except ValueError:
                print("Nilai harus berupa angka.")

    except ValueError:
        print("Jumlah mahasiswa harus berupa bilangan bulat.")

def tampilkan_data(data):
    if not data:
        print("Data kosong.")
    else:
        print("\nDaftar Nilai Mahasiswa")
        print("{:<10} {:<10}".format("NIM", "Nilai"))

        for nim, nilai in data.items():
            print("{:<10} {:<10}".format(nim, nilai))


def cari_data(data):
    if not data:
        print("Data kosong.")
        return

    # Tampilkan semua data terlebih dahulu
    tampilkan_data(data)

    nim = input("\nMasukkan NIM yang dicari: ")

    if nim in data:
        print("\nData ditemukan")
        print("NIM   :", nim)
        print("Nilai :", data[nim])
    else:
        print("NIM tidak ditemukan.")


def hapus_data(data):
    if not data:
        print("Data kosong.")
        return

    # Tampilkan seluruh data terlebih dahulu
    tampilkan_data(data)

    nim = input("\nMasukkan NIM yang akan dihapus: ")

    if nim in data:
        print("\nData yang akan dihapus")
        print("NIM   :", nim)
        print("Nilai :", data[nim])

        # Langsung hapus data
        del data[nim]

        print("Data berhasil dihapus.")
    else:
        print("NIM tidak ditemukan.")


def hitung_rata_rata(data):
    if not data:
        print("Data kosong.")
    else:
        rata_rata = sum(data.values()) / len(data)
        print("Rata-rata nilai =", round(rata_rata, 2))


def main():
    data = {}

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data(data)

        elif pilihan == "2":
            tampilkan_data(data)

        elif pilihan == "3":
            cari_data(data)

        elif pilihan == "4":
            hapus_data(data)

        elif pilihan == "5":
            hitung_rata_rata(data)

        elif pilihan == "6":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")


main()