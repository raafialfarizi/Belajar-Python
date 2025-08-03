def tampilkan_menu():
    print("===== Selamat Datang di Toko =====")
    print("1. Tambah Item")
    print("2. Hapus Item")
    print("3. Lihat Total")
    print("4. Selesai dan Cetak Struk")
    print("=================================")

def cetak_struk(item_list):
    print("\n========== STRUK PEMBELIAN ==========")
    total_bayar = 0
    for item, detail in item_list.items():
        print(f"{item}: {detail['jumlah']} x {detail['harga']} = {detail['jumlah'] * detail['harga']}")
        total_bayar += detail['jumlah'] * detail['harga']
    print(f"Total Bayar: Rp {total_bayar}")
    print("====================================\n")

def kasir():
    item_list = {}
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == '1':
            item = input("Nama barang: ")
            harga = int(input("Harga barang: "))
            jumlah = int(input("Jumlah barang: "))
            if item in item_list:
                item_list[item]['jumlah'] += jumlah
            else:
                item_list[item] = {'harga': harga, 'jumlah': jumlah}

        elif pilihan == '2':
            item = input("Nama barang yang ingin dihapus: ")
            if item in item_list:
                del item_list[item]
                print(f"{item} telah dihapus dari keranjang.")
            else:
                print(f"{item} tidak ditemukan.")

        elif pilihan == '3':
            cetak_struk(item_list)

        elif pilihan == '4':
            cetak_struk(item_list)
            print("Terima kasih telah berbelanja!")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

# Menjalankan program kasir
kasir()
