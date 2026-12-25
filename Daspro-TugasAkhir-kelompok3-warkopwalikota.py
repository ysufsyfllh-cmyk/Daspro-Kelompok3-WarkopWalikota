#======================================================
# TUGAS AKHIR PROJECT MATA KULIAH DASAR PEMOGRAMAN
# STUDI KASUS : SISTEM KASIR WARKOP WALIKOTA
# ANGGOTA 1   : [YUNITA] [NIM 266250067]
# ANGGOTA 2   : [DANYA] [NIM 266250094]
# ANGGOTA 3   : [NAZWA VILONA] [NIM 266250083]
# ANGGOTA 4   : [MOH.YUSUF SAIFULLAH] [NIM 266250077]
#======================================================

# pembuat fungsi : [Yunita] ([NIM: 266250076])
# TUGAS          : Fungsi menu & validasi stok (list pararel)
def anggota1_proses_pesanan(kode_menu, nama_menu, kategori_menu, harga_menu, stok_menus):
k_kode, k_nama, k_kat, k_harga, k_qty, k_sub = [],[],[],[],[],[]
while true:
    print("\n=== DAFTAR MENU WARKOP WALIKOTA ===")
    for i in range(len(kode_menu)):
        print(str(kode_menu[i] + ". " + nama_menu[i] + " (" + Kategori_menu[i]) + " [stok: "+ str(stok_menu[i] + ']")
    print("0. selesai memesan")

    pilih = input("pilih kode menu (0-4): ")
    if not pilih.isdigit():
        print("input tidak valid! masuka angka kode menu.")
        continue
    kode = int(pilih)
    if kode == 0:

       break
    if kode not in kode_menu:
       print(" kode menu tidak ditemukan! silakan coba lagi.")
       continue 

    idx = kode_menu.indek(kode)
    if stok_menu[idx] <= 0:
       print("maaf, stok " + nama_menu[idx] + "sudah habis!")
       continue 

     qty_str = input("masukan jumlah porsi " + nama_menu[idx] +": ")
     if not qty_str.isdigit() or int(qty_str) <=0:
         print ("jumlah porsi harus angka positif (minimal 1)!")
         continue 
     qty = int(qty_str)
     if qty > stok_menu[idx]:
        print("stok tidak mencukupi! sisa stok saat ini:" + str stok_menu[idx]) + " porsi.")
        continue 

      if input ("tambahkan " + str(qty) + "x " + nama_menu[idx]) + "ke pesanan? (/n): ").lower() == "y":
         stok_menu[idx] -= qty
         if kode in k_kode:
            pos = k_kodd.index(kode)
            k_qty[pos] += qty
            k_sub[pos] = k_qty[pos] * harga_menu[idx]
         else:
            k_kode.append(kode_menu[idx])
            k_nama.append(nama_menu[idx])
            k_kat.append(kategori_menu[idx])
            k_harga.append(harga_menu[idx])
            k_qty.append(qty)
            k_sub.append(qty * harga_menu[idx])
          print("pesanan ditambahkan! sisa stok " + nama_menu[idx] + ": " + str(stok_menu[idx]))
     
       else:
          print ("item dibatalkan.")
    return k_nama,k_kat, k_harga, k_qty, k_sub 

         
# Pembuat Fungsi : [DANYA] ([NIM 266250094])
# Tugas          :Fungsi Diskon & Biaya Khusus Varia Kelompok 3
def anggota2_hitung_diskon_biaya(k_nama, k_kat, k_qty, k_sub):
    subtotal = 0
    jml_makanan = 0
    for i in range(len(k_sub)):
        subtotal += k_sub[i]
        if k_kat[i] == "makanan":
            jml_makanan += k_qty[i]
    diskon_khusus = int(subtotal * 0.12) if len(k_nama) >= 2 else 0
    biaya_bungkus = jml_makanan * 1500
    return subtotal, diskon_khusus, biaya_bungkus


# Pembuat Fungsi :[NAZWA VILONA] ([266250083])
# Tugas          : Fungsi Validasi String Voucher Kelompok 3
def anggota3_cek_voucher(kode_voucher, nim_ketua):
    if len(kode_voucher) != 8 or kode_voucher[2:5] != "WKP" or not kode_voucher[6:8].isdigit():
        return False
    return int(kode_voucher[6]) * int(kode_voucher[7]) == int(nim_ketua[-2:])
    

# PEMBUAT FUNGSI : [MOHAMMAD YUSUF SYAIFULLAH] ([NIM 266250077])
# TUGAS          : FUNGSI CETAK STRUK, SIMPAN RIWAYAT ('a'), & BACA LAPORAN ('r')
def anggota4_laporan_harian(mode_aksi, nama_pelanggan="", list_nama=None, list_qty=None, list_subtotal=None, subtotal=0, diskon_khusus=0, diskon_voucher=0, biaya_bungkus=0, total_akhir=0) :
    nama_file = "laporan_warkot_walikota.txt"  
    garis = "=" * 44
    if mode_aksi == "TRANSAKSI":
        print("\n" + garis + "\n            STRUK WARKOP WALIKOTA\n" + garis)
        print("pelanggan : " + nama_pelanggan )
        print("-" * 44)
        for i in range(len(list_nama)) :
            print(list_nama[i] + " (" + str(list_qyt[i]) + "x) : "
            "Rp " + str(list_subtotal[i]))
        print("-" * 44)
        print("Subtotal Belanja : Rp " + str(subtotal))
        print("Diskon Menu (12%): -Rp " + str(diskon_khusus))
        print("Potongan Voucher : -Rp " + str(diskon_voucher))
        print("Biaya Bungkus    : +Rp " + str(biaya_bungkus))
        print(garis + "\nTOTAL BAYAR      : Rp " + str(total_akhir) + "\n" + garis + "\n")

f = open(nama_file, "a")
        f.write("Pelanggan: " + nama_pelanggan + " | Total: " + str(total_akhir) + "\n")
        f.close()
     elif mode_aksi == "TUTUP_KASIR":
        print("\n" + garis + "\n      REKAP LAPORAN PENDAPATAN HARIAN\n" + garis)
        f = open(nama_file, "a")
        f.close()
        f = open(nama_file, "r")
        baris_data = f.readlines()
        f.close()

        if len(baris_data) == 0:
            print("Belum ada transaksi yang tercatat hari ini.")
         else:
            total_pendapatan = 0
            no = 1
            for baris in baris_data:
                bersih = baris.strip()
                if bersih != "":
                     print(str(no) + ". " + bersih)
                    bagian = bersih.split("Total: ")
                    if len(bagian) == 2 and bagian[1].isdigit():
                        total_pendapatan += int(bagian[1])
                    no += 1
                print("-" * 44)
            print("TOTAL PENDAPATAN HARIAN : Rp " + str(total_pendapatan))
        print(garis + "\n")

def jalankan_kasir():
    kode_menu = [1, 2, 3, 4]
    nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
    kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
    harga_menu = [15000, 12000, 18000, 10000]
    stok_menu = [10, 8, 5, 12]
     nim_ketua = "240101012"

   print("=" * 44 + "\n  SISTEM KASIR WARKOP WALIKOTA - KELOMPOK 3\n" + "=" * 44)
    while True
          print("\nMenu Utama Kasir:\n1. Layani Pelanggan Baru\n2. TUTUP KASIR (Lihat Rekap Harian & Keluar)")
        pilihan = input("Pilih opsi (1/2): ")
        if pilihan == "1":
            nama_pelanggan = input("\nMasukkan Nama Pelanggan: ").strip()
            if nama_pelanggan == "":
                 nama_pelanggan = "Pelanggan Umum"

          k_nama, k_kat, k_harga, k_qty, k_sub = anggota1_proses_pesanan(
                kode_menu, nama_menu, kategori_menu, harga_menu, stok_menu
          )
           if len(k_nama) == 0:
                print("Tidak ada pesanan yang dibuat. Kembali ke menu utama.")
                continue

          subtotal, diskon_khusus, biaya_bungkus = anggota2_hitung_diskon_biaya(k_nama, k_kat, k_qty, k_sub)
            diskon_voucher = 0
             if input("Apakah pelanggan memiliki kode voucher? (y/n): ").lower() == "y":
                if anggota3_cek_voucher(input("Masukkan kode voucher (8 karakter): "), nim_ketua):
                     print("Voucher VALID! Mendapatkan potongan Rp 5.000.")
                    diskon_voucher = 5000
                else:
                    print("Maaf, kode voucher TIDAK VALID.")

                   total_akhir = subtotal - diskon_khusus - diskon_voucher + biaya_bungkus
                   if total_akhir < 0:
                total_akhir = 0
              anggota4_laporan_harian("TRANSAKSI", nama_pelanggan, k_nama, k_qty, k_sub, subtotal, diskon_khusus, diskon_voucher, biaya_bungkus, total_akhir)
        elif pilihan == "2":
             anggota4_laporan_harian("TUTUP_KASIR")
            print("Shift kasir ditutup. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 1 atau 2.")

jalankan_kasir()
