# Daspro-Kelompok7-WarkopWalikota

## Anggota dan Pembagian Tugas

| Nama | NIM | Bagian | Fungsi |
|---|---|---|---|
| Zahra | 266250118 | Menu dan validasi stok | `zahra_pilih_menu()` |
| Atifah | 266250119 | Diskon, biaya tambahan, dan voucher | `atifah_hitung_diskon()`, `atifah_cek_voucher()` |
| Hikma | 266250117 | Struk, tutup kasir, dan program utama | `hikma_laporan_harian()` |

## Cara Menjalankan

Butuh Python 3, tanpa library tambahan. Buka terminal di folder program, lalu jalankan:

```bash
python TugasAkhir_Kelompok7_WarkopWalikota.py
```

Di sebagian komputer perintahnya `python3`.

## Daftar Menu

| Kode | Menu | Kategori | Harga | Stok awal |
|---|---|---|---|---|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp15.000 | 10 |
| 2 | Es Teh Tarik | Minuman Dingin | Rp12.000 | 8 |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp18.000 | 5 |
| 4 | Jalangkote (isi 3) | Makanan | Rp10.000 | 12 |

## Alur Penggunaan

1. Masukkan nama pelanggan (minimal 3 karakter).
2. Pilih kode menu dan jumlah porsi. Ulangi sesuai kebutuhan, lalu ketik `0` jika selesai.
3. Konfirmasi pesanan dengan `Y`. Masukan lain membatalkan pesanan.
4. Masukkan kode voucher, atau tekan Enter jika tidak punya.
5. Struk tampil dan transaksi disimpan.
6. Ketik `TUTUP KASIR` pada kolom nama untuk melihat rekap dan keluar.

## Aturan Perhitungan

- **Diskon khusus 10%** dari subtotal, jika jumlah porsi makanan sama dengan jumlah porsi minuman.
- **Voucher Rp5.000**, jika kode panjangnya tepat 10 karakter dan 3 karakter terakhirnya adalah 3 huruf pertama nama pelanggan yang dibalik. Huruf besar atau kecil tidak berpengaruh.
- **Biaya layanan Rp2.000** hanya dikenakan jika pelanggan mendapat diskon (khusus atau voucher).

```
Total = Subtotal - Diskon Khusus - Diskon Voucher + Biaya Layanan
```

## Contoh Perhitungan

Pelanggan **Budi** memesan 1 Kopi Susu Gula Aren dan 1 Pisang Epe, dengan voucher `WARKOPXDUB`.

| Rincian | Jumlah |
|---|---|
| Subtotal | Rp33.000 |
| Diskon khusus (10%) | - Rp3.300 |
| Diskon voucher | - Rp5.000 |
| Biaya layanan | + Rp2.000 |
| **Total** | **Rp26.700** |

## Penyimpanan Laporan

Setiap transaksi ditambahkan ke file `laporan_warkop_walikota.txt`, yang dibuat otomatis di folder tempat program dijalankan. Saat tutup kasir, program membaca baris `TOTAL =` untuk menghitung jumlah transaksi dan total pendapatan.

## Keterbatasan

- Stok kembali ke nilai awal setiap kali program dijalankan ulang.
- File laporan tidak dipisah per tanggal, sehingga rekap mencakup semua transaksi yang pernah tersimpan. Hapus atau pindahkan file tersebut untuk memulai rekap hari baru.
