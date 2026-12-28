# PROJECT DASAR PEMROGRAMAN
# WARKOP WALIKOTA - KELOMPOK 7
# Anggota:
# Zahra  - NIM: (266250118)
# Atifah - NIM: (266250119)
# Hikma  - NIM: (266250117)


# DATA MENU (LIST PARALEL)

kode_menu = [1, 2, 3, 4]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga = [15000, 12000, 18000, 10000]
stok = [10, 8, 5, 12]

# BAGIAN 1 - ZAHRA
# MENU DAN VALIDASI STOK
# Identitas pembuat fungsi: Zahra
def zahra_pilih_menu():

    jumlah_pesan = [0, 0, 0, 0]

    subtotal = 0
    makanan = 0
    minuman = 0
    detail = ""

    while True:

        print("\n===== MENU WARKOP WALIKOTA =====")

        for i in range(4):
            print(kode_menu[i], nama_menu[i], "Rp", harga[i], "Stok:", stok[i])

        print("0. Selesai")

        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            break

        if pilihan.isdigit():

            pilihan = int(pilihan)

            if pilihan >= 1 and pilihan <= 4:

                indeks = pilihan - 1

                jumlah = input("Jumlah porsi: ")

                if jumlah.isdigit():

                    jumlah = int(jumlah)

                    if jumlah > 0 and jumlah <= stok[indeks] - jumlah_pesan[indeks]:

                        jumlah_pesan[indeks] += jumlah
                        subtotal += harga[indeks] * jumlah

                        if kategori[indeks] == "Makanan":
                            makanan += jumlah
                        else:
                            minuman += jumlah

                        detail += nama_menu[indeks] + " x " + str(jumlah) + "\n"

                        print("Pesanan berhasil ditambahkan.")

                    else:
                        print("Stok tidak cukup.")

                else:
                    print("Masukkan angka yang benar.")

            else:
                print("Kode menu tidak tersedia.")

        else:
            print("Input tidak valid.")

    if subtotal == 0:
        return 0, 0, 0, "", False

    print("Subtotal: Rp", subtotal)

    konfirmasi = input("Konfirmasi pesanan (Y/T): ").upper()

    if konfirmasi == "Y":

        for i in range(4):
            stok[i] -= jumlah_pesan[i]

        return subtotal, makanan, minuman, detail, True

    else:
        print("Pesanan dibatalkan.")
        return 0, 0, 0, "", False

# BAGIAN 2 - ATIFAH
# DISKON DAN BIAYA TAMBAHAN
# Identitas pembuat fungsi: Atifah
def atifah_hitung_diskon(subtotal, makanan, minuman, voucher):

    diskon_khusus = 0
    diskon_voucher = 0
    biaya_layanan = 0

    if makanan == minuman and makanan > 0:
        diskon_khusus = subtotal * 10 // 100

    if voucher:
        diskon_voucher = 5000

    # Biaya layanan gratis jika pelanggan tidak mendapat diskon lain.
    if diskon_khusus > 0 or diskon_voucher > 0:
        biaya_layanan = 2000

    total = subtotal - diskon_khusus - diskon_voucher + biaya_layanan

    return diskon_khusus, diskon_voucher, biaya_layanan, total


# BAGIAN 3 - ATIFAH
# VALIDASI KODE VOUCHER
# Identitas pembuat fungsi: Atifah
def atifah_cek_voucher(nama, kode):

    tiga_huruf = nama[:3]
    huruf_balik = tiga_huruf[::-1]

    if len(kode) == 10 and kode[-3:] == huruf_balik:
        return True
    else:
        return False

# BAGIAN 4 - HIKMA
# CETAK STRUK DAN TUTUP KASIR
# Identitas pembuat fungsi: Hikma
def hikma_laporan_harian(aksi, nama="", detail="", subtotal=0, diskon=0, voucher=0, biaya=0, total=0):

    if aksi == "struk":

        print("\n===== STRUK WARKOP WALIKOTA =====\n")
        print("Nama pelanggan:", nama)
        print("Detail pesanan:")
        print(detail)
        print("Subtotal: Rp", subtotal)
        print("Diskon khusus: Rp", diskon)
        print("Diskon voucher: Rp", voucher)
        print("Biaya layanan: Rp", biaya)
        print("TOTAL: Rp", total)
        
        file = open("laporan_warkop_walikota.txt", "a")

        file.write("Pelanggan: " + nama + "\n")
        file.write("Detail pesanan:\n")
        file.write(detail)
        file.write("Subtotal: " + str(subtotal) + "\n")
        file.write("Diskon khusus: " + str(diskon) + "\n")
        file.write("Diskon voucher: " + str(voucher) + "\n")
        file.write("Biaya layanan: " + str(biaya) + "\n")
        file.write("TOTAL = " + str(total) + "\n")
        file.write("------------------------------\n")

        file.close()

        print("Transaksi berhasil disimpan.")

    elif aksi == "tutup":

        pendapatan = 0
        transaksi = 0

        # Membuat file laporan jika belum ada.
        file = open("laporan_warkop_walikota.txt", "a")
        file.close()

        # Membaca seluruh transaksi yang sudah tersimpan.
        file = open("laporan_warkop_walikota.txt", "r")

        for baris in file:

            baris = baris.strip()

            # Mengambil angka hanya dari baris TOTAL.
            if baris.startswith("TOTAL ="):

                bagian_total = baris.split("=", 1)

                if len(bagian_total) == 2:
                    angka = bagian_total[1].strip()

                    if angka.isdigit():
                        pendapatan += int(angka)
                        transaksi += 1

        file.close()

        print("\n===== LAPORAN HARIAN =====")
        print("Jumlah transaksi:", transaksi)
        print("Total pendapatan: Rp", pendapatan)
        print("Kasir ditutup.")


# BAGIAN 5 - HIKMA
# PROGRAM UTAMA
print("SELAMAT DATANG DI WARKOP WALIKOTA")

while True:

    nama = input("\nNama pelanggan (TUTUP KASIR untuk selesai): ").strip().upper()

    if nama == "TUTUP KASIR":
        hikma_laporan_harian("tutup")
        break

    elif len(nama) < 3:
        print("Nama minimal 3 huruf.")

    else:

        subtotal, makanan, minuman, detail, status = zahra_pilih_menu()

        if status:

            kode = input("Masukkan voucher: ").strip().upper()

            voucher_valid = atifah_cek_voucher(nama, kode)

            if voucher_valid:
                print("Voucher valid!")
            else:
                print("Voucher tidak valid.")

            diskon, potongan, biaya, total = atifah_hitung_diskon(subtotal, makanan, minuman, voucher_valid)
            
            hikma_laporan_harian("struk", nama, detail, subtotal, diskon, potongan, biaya, total)
