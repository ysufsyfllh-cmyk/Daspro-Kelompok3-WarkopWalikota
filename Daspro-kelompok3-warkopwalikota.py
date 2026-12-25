#=====================================================
# TUGAS AKHIR PROJECT MATA KULIAH DASAR PEMOGRAMAN
# STUDI KASUS : SISTEM KASIR WARKOP WALIKOTA
# ANGGOTA 1   : [YUNITA] [NIM 266250067]
# ANGGOTA 2   : [DANYA] [NIM 266250094]
# ANGGOTA 3   : [NAZWA VILONA] [NIM 266250083]
# ANGGOTA 4   : [MOH.YUSUF SAIFULLAH] [NIM 266250077]
#=====================================================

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
    
