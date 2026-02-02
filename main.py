saldo = 0
pemasukan_list = []
pengeluaran_list = []

def tambah_pemasukan():
    global saldo
    while True:
        jumlah = input("Masukkan jumlah pemasukan: ")
        try:
            jumlah = float(jumlah)
            if jumlah <= 0:
                print("Masukkan jumlah positif.")
                continue
            saldo += jumlah
            pemasukan_list.append(jumlah)
            print(f"Pemasukan sebesar {jumlah:.2f} berhasil ditambahkan. Saldo sekarang: {saldo:.2f}")
            break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

def tambah_pengeluaran():
    global saldo
    while True:
        jumlah = input("Masukkan jumlah pengeluaran: ")
        try:
            jumlah = float(jumlah)
            if jumlah <= 0:
                print("Masukkan jumlah positif.")
                continue
            if jumlah > saldo:
                print("Saldo tidak cukup.")
                return
            pengeluaran_list.append(jumlah)
            saldo -= jumlah
            print(f"Pengeluaran sebesar {jumlah:.2f} berhasil dikurangkan. Saldo sekarang: {saldo:.2f}")
            break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

def lihat_saldo():
    print("=== Saldo Saat Ini ===")
    print(f"Saldo: Rp {saldo:,.2f}")

def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Keluar")
    print("5. Laporan")

def laporan():
    print("=== Laporan Transaksi ===")
    total_in = sum(pemasukan_list)
    total_out = sum(pengeluaran_list)
    print(f"Total pemasukan: Rp {total_in:,.2f} ({len(pemasukan_list)} transaksi)")
    if pemasukan_list:
        print("Rincian pemasukan:")
        for i, v in enumerate(pemasukan_list, 1):
            print(f" {i}. Rp {v:,.2f}")
    print()
    print(f"Total pengeluaran: Rp {total_out:,.2f} ({len(pengeluaran_list)} transaksi)")
    if pengeluaran_list:
        print("Rincian pengeluaran:")
        for i, v in enumerate(pengeluaran_list, 1):
            print(f" {i}. Rp {v:,.2f}")
    print()
    print(f"Saldo saat ini: Rp {saldo:,.2f}")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        print("Terima kasih!")
        break
    elif pilihan == "5":
        laporan()
    else:
        print("Pilihan tidak valid")