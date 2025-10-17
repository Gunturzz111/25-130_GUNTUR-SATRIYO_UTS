# Buatlah program Kasir Toko Sembako “Maju Jaya” yang dapat menghitung total belanja pelanggan
# dengan ketentuan berikut:

# 1. Toko menyediakan 3 jenis barang:
# a. Beras → Rp. 12.000/kg
# b. Gula → Rp. 14.000/kg
# c. Minyak → Rp. 20.000/liter
# 2. Pelanggan bisa membeli lebih dari satu jenis barang (gunakan perulangan untuk menambah item).
# 3. Pelanggan bisa membeli lebih dari satu jumlah barang yang sama
# 4. Jika total belanja lebih dari Rp. 100.000, maka pelanggan mendapat diskon 10%.
# Jika lebih dari Rp. 200.000, maka diskon menjadi 15%. Dan diskon 10% jika Subtotal lebih dari Rp.
# 150.000.00 (Tidak berlaku kelipatan)
# 5. Jika pelanggan memiliki member card, maka mendapat tambahan diskon 5% dari total akhir.
# 6. Setelah satu transaksi selesai, tanyakan apakah ingin melayani pelanggan berikutnya (looping)
# 7. Dibuat secara kompleks (memperhitungkan setiap kondisi benar/salah)


# 8. Gunakan Tools VSCode
# 9. MATIKAN Internet dan DISABLE Extension VSCode.
# Pengumpulan melalui Classroom dan Github dengan penamaan file rar/zip: UTS_ALPRO1A_NIM_NAMA
# Contoh: UTS_ALPRO1A_25-079_BUDI PEKERTI
# File berisi Code, Screenshoot, dan README (Penjelasan)

# while True:
#         barang = input("Masukkan nama barang (atau ketik 'selesai' jika sudah selesai): ")
#         if barang.lower() == 'selesai':
#             break

#         while True:
#             harga = int(input(f"Masukkan harga {barang}: Rp "))
#             if harga < 0:
#                 print(" Harga harus positif !!! Silakan masukkan lagi.")
#             else:
#                 break


print("=== KASIR TOKO SEMBAKO 'MAJU JAYA' ===")

while True:
    total = 0

    while True:
        print("\nDaftar Barang:")
        print("1. Beras  = Rp 12.000/kg")
        print("2. Gula   = Rp 14.000/kg")
        print("3. Minyak = Rp 20.000/liter")

        pilihan = input("Pilih barang (1-3) atau ketik 'selesai' jika sudah: ")

        if pilihan.lower() == "selesai":
            break

        if pilihan == "1":
            harga = 12000
            nama = "Beras"
        elif pilihan == "2":
            harga = 14000
            nama = "Gula"
        elif pilihan == "3":
            harga = 20000
            nama = "Minyak"
        else:
            print("Pilihan tidak valid.")
            continue

        jumlah = float(input(f"Masukkan jumlah {nama} (kg/liter): "))
        subtotal = harga * jumlah
        total += subtotal
        print(f"{nama} ({jumlah} x Rp {harga:,}) = Rp {subtotal:,.0f}")

    # Diskon belanja
    diskon = 0
    if total > 200000:
        diskon = 0.15
    elif total > 150000:
        diskon = 0.10
    elif total > 100000:
        diskon = 0.10

    total_diskon = total - (total * diskon)

    # Diskon member
    member = input("Apakah memiliki member card? (y/n): ").lower()
    if member == "y":
        total_diskon -= total_diskon * 0.05

    print("\n=== TOTAL BELANJA ===")
    print(f"Subtotal : Rp {total:,.0f}")
    print(f"Diskon   : {int(diskon*100)}%")
    print(f"Total Akhir: Rp {total_diskon:,.0f}")
    print("Terima kasih telah berbelanja di Toko 'Maju Jaya'!\n")

    lanjut = input("Layani pelanggan berikutnya? (y/n): ").lower()
    if lanjut != "y":
        print("Program selesai.")
        break








    


