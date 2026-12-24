#================================================
# TUGAS AKHIR PROJEK MATA KULIAH DASAR PEMOGRAMAN
# STUDI KASUS : SISTEM KASIR WARKOP WALIKOTA
# ANGGOTA 1   : [YUNITA_266250076]
# ANGGOTA 2   : [DANYA_266250094]
# ANGGOTA 3   : [NAZWA VILONA_266250083]
# ANGGOTA 4   : [MOH. YUSUF SAIFULLAH_266250077]
#================================================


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
