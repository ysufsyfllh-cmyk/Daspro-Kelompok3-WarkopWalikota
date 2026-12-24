# Pembuat Fungsi : [DANYA] ([NIM 266250094])
# Tugas          : Fungsi Diskon & Biaya Varian Khusus Kelompok 3
def anggota2_hitung_diskon_biaya(K_nama, K_kat, K_qty, K_sub) :
    subtotal = 0
    jml_makanan = 0
    for i in range(len(K_sub)) :
        subtotal += K_sub[i]
        if K_kat[i] == "Makanan":
            jml_makanan += K_qty[i]
    diskon_khusus = int(subtotal * 0.12) if len (K_nama) >= 2 else 0
    biaya_bungkus = jml_makanan * 1500
    return subtotal, diskon_khusus, biaya_bungkus
