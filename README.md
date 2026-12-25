# Sistem Kasir Warkop Walikota — Kelompok 3

Tugas Akhir Project Mata Kuliah Dasar Pemrograman: aplikasi kasir berbasis terminal (CLI) menggunakan Python murni tanpa library eksternal. Program melayani antrean pelanggan secara berulang dalam satu shift harian, memantau stok secara real-time dengan list paralel, menerapkan aturan bisnis **Kelompok 3**, serta menyimpan dan merekap transaksi harian ke `laporan_warkop_walikota.txt`.

## Identitas & Pembagian Tugas Kelompok 3

| Peran | Nama | NIM | Fungsi Utama | Tanggung Jawab |
|---|---|---|---|---|
| Anggota 1 | Yunita | 266250076 | `anggota1_proses_pesanan` | Menampilkan menu, memvalidasi input & stok pada list paralel, serta mengurangi stok secara real-time. |
| Anggota 2 | Danya | 266250094 | `anggota2_hitung_diskon_biaya` | Menghitung subtotal, diskon khusus 12%, dan biaya bungkus Rp 1.500 per item kategori Makanan. |
| Anggota 3 | Nazwa Vilona | 266250083 | `anggota3_cek_voucher` | Memvalidasi kode voucher 8 karakter (`WKP` di indeks 2..4 dan hasil kali 2 digit akhir = 2 digit akhir NIM ketua). |
| Anggota 4 | Moh. Yusuf Saifullah | 266250077 | `anggota4_laporan_harian` | Mencetak struk transaksi, menyimpan riwayat ke `laporan_warkop_walikota.txt` (mode `'a'`), dan membaca rekap harian (mode `'r'`). |

---

## Data Menu Awal (List Paralel)

Data menu disimpan pada list terpisah di dalam `jalankan_kasir()`:

| Kode | Nama Menu | Kategori | Harga Satuan | Stok Awal |
|---|---|---|---|---|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp 15.000 | 10 porsi |
| 2 | Es Teh Tarik | Minuman Dingin | Rp 12.000 | 8 porsi |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 porsi |
| 4 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 porsi |

---

## Aturan Bisnis Khusus Kelompok 3

1. **Diskon Khusus:** diskon **12%** dari subtotal (`int(subtotal * 0.12)`) jika pelanggan memesan **minimal 2 jenis menu berbeda** (`len(k_nama) >= 2`).
2. **Validasi String Voucher (Bonus Rp 5.000):**
   - Panjang tepat **8 karakter**.
   - Indeks `2..4` (`kode_voucher[2:5]`) bernilai `"WKP"`.
   - Dua karakter terakhir (`kode_voucher[6:8]`) berupa angka yang hasil kalinya (`int(kode_voucher[6]) * int(kode_voucher[7])`) sama dengan 2 digit terakhir `nim_ketua` (`"266250012"` → `12`).
3. **Biaya Tambahan:** biaya bungkus **Rp 1.500 per item** untuk kategori `Makanan`. Kategori `Minuman Dingin` tidak dikenai biaya bungkus.

---

## Cara Menjalankan Program

1. Pastikan Python 3 sudah terpasang di komputer.
2. Masuk ke folder repositori `Daspro-Kelompok3-WarkopWalikota`.
3. Jalankan perintah berikut di terminal:
   ```bash
   python TugasAkhir_Kelompok3_WarkopWalikota.py
   ```

### Contoh Input Uji (Diskon 12% + Biaya Bungkus + Voucher Valid)

Masukkan satu nilai per baris:

```text
1
Danya
1
1
3
1
0
y
ABWKPX34
2
```

Hasil perhitungan:

- 1 Kopi Susu Gula Aren (`Minuman Dingin`) = Rp 15.000
- 1 Pisang Epe Cokelat Keju (`Makanan`) = Rp 18.000
- Subtotal = **Rp 33.000**
- Diskon Menu (12%, 2 jenis menu berbeda) = **-Rp 3.960**
- Potongan Voucher (`ABWKPX34`: `WKP` di indeks `2..4`, `3 * 4 = 12`) = **-Rp 5.000**
- Biaya Bungkus (1 item `Makanan`) = **+Rp 1.500**
- **TOTAL BAYAR** = **Rp 25.540** (sama dengan `TOTAL PENDAPATAN HARIAN` saat `TUTUP KASIR`)

---

## Batasan Teknis & Ketentuan Repositori

- Tidak menggunakan perintah `import` (Python murni tanpa library eksternal).
- Tidak menggunakan `dict` (`{}`), `set`, list comprehension, `lambda`, `try-except`, maupun OOP (`class`).
- Hanya memakai variabel, tipe data primitif, list paralel, string slicing/method dasar, `if-elif-else`, `while`/`for`, `def`, dan `open()`.
- Repositori GitHub bersifat **Private** dengan nama `Daspro-Kelompok3-WarkopWalikota` dan memuat `TugasAkhir_Kelompok3_WarkopWalikota.py` serta `README.md`.
- Setiap anggota melakukan commit bertahap (minimal 4–5 commit) menggunakan akun GitHub masing-masing.
