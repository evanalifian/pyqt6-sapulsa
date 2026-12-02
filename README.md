# SaPulsa

Aplikasi desktop penjualan pulsa dan paket data, dibangun dengan **Python** dan **PyQt6**, dengan penyimpanan data lokal menggunakan **SQLite**.

> Proyek UAS mata kuliah **Pemrograman Desktop**.

---

## Status Proyek

Proyek ini masih dalam tahap **awal pengembangan**:

- Selesai: skema database sudah dirancang dan dibuat otomatis lewat `main.py`
- Dalam pengembangan: antarmuka (UI) masih berupa jendela dasar `SaPulsa` dengan satu tombol sebagai placeholder
- Belum dikerjakan: fitur CRUD, login kasir, dan transaksi belum diimplementasikan

## Rencana Fitur

Berdasarkan struktur database, aplikasi ini ditujukan untuk:

- Login kasir
- Pengelolaan data pelanggan
- Pengelolaan operator seluler dan paket (pulsa / paket data)
- Pencatatan transaksi penjualan beserta rincian itemnya
- Pencatatan harga beli dan harga jual untuk menghitung keuntungan

## Teknologi

| Komponen | Keterangan |
|---|---|
| Bahasa | Python 3 |
| GUI | PyQt6 |
| Database | SQLite (modul bawaan `sqlite3`) |

## Cara Menjalankan

1. Clone repositori

   ```bash
   git clone https://github.com/evanalifian/pyqt6-sapulsa.git
   cd pyqt6-sapulsa
   ```

2. (Opsional) Buat virtual environment

   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   ```

3. Pasang dependensi

   ```bash
   pip install PyQt6
   ```

4. Jalankan aplikasi

   ```bash
   python main.py
   ```

Saat pertama kali dijalankan, file database `sapulsa.sqlite` akan dibuat otomatis di folder yang sama.

## Database

Database menggunakan **SQLite** dengan nama file `sapulsa.sqlite`. Seluruh skema dibuat oleh class `Database` di `main.py` setiap kali aplikasi dijalankan. Class ini membuka koneksi, membuat 6 tabel, lalu melakukan `commit` dan menutup koneksi.

### Daftar Tabel

#### `pelanggan`
Data pelanggan yang membeli pulsa.

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_pelanggan` | INTEGER | **PK**, autoincrement |
| `nama_pelanggan` | TEXT | wajib diisi |
| `no_hp` | TEXT | wajib diisi |
| `alamat` | TEXT | opsional |

#### `kasir`
Akun petugas yang melayani transaksi.

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_kasir` | INTEGER | **PK**, autoincrement |
| `nama_kasir` | TEXT | wajib diisi |
| `username` | TEXT | **UNIQUE**, wajib diisi |
| `password` | TEXT | wajib diisi |

#### `operator`
Operator seluler (contoh: Telkomsel, XL, dan sebagainya).

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_operator` | INTEGER | **PK**, autoincrement |
| `nama_operator` | TEXT | wajib diisi |

#### `paket`
Produk yang dijual: pulsa atau paket data milik suatu operator.

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_paket` | INTEGER | **PK**, autoincrement |
| `id_operator` | INTEGER | **FK** → `operator.id_operator` |
| `nama_paket` | TEXT | wajib diisi |
| `jenis` | TEXT | jenis produk, wajib diisi |
| `harga_beli` | INTEGER | harga modal |
| `harga_jual` | INTEGER | harga jual ke pelanggan |

#### `transaksi`
Header transaksi penjualan.

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_transaksi` | TEXT | **PK** (berupa teks, bukan autoincrement, misalnya kode/nomor nota) |
| `tanggal` | TEXT | tanggal transaksi |
| `id_pelanggan` | INTEGER | **FK** → `pelanggan.id_pelanggan` |
| `id_kasir` | INTEGER | **FK** → `kasir.id_kasir` |
| `total_bayar` | INTEGER | total pembayaran |
| `metode_bayar` | TEXT | metode pembayaran |
| `status` | TEXT | status transaksi |

#### `detail_transaksi`
Rincian item pada setiap transaksi.

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id_detail` | INTEGER | **PK**, autoincrement |
| `id_transaksi` | TEXT | **FK** → `transaksi.id_transaksi` |
| `id_paket` | INTEGER | **FK** → `paket.id_paket` |
| `no_tujuan` | TEXT | nomor HP yang diisi pulsanya |
| `jumlah` | INTEGER | jumlah item |
| `harga_satuan` | INTEGER | harga per item saat transaksi |
| `subtotal` | INTEGER | `jumlah` × `harga_satuan` |

### Relasi Antar Tabel

| Relasi | Kardinalitas | Penjelasan |
|---|---|---|
| `operator` → `paket` | 1 : N | satu operator punya banyak paket |
| `pelanggan` → `transaksi` | 1 : N | satu pelanggan bisa punya banyak transaksi |
| `kasir` → `transaksi` | 1 : N | satu kasir melayani banyak transaksi |
| `transaksi` → `detail_transaksi` | 1 : N | satu transaksi terdiri dari satu atau lebih item |
| `paket` → `detail_transaksi` | 1 : N | satu paket bisa muncul di banyak detail transaksi |

### ERD

![ERD SaPulsa](docs/ERD.jpeg)

Sumber diagram (PlantUML) ada di [`docs/erd.puml`](docs/erd.puml).

### Catatan Penting tentang Database

Kode saat ini memiliki beberapa perilaku yang perlu diperhatikan:

1. **Data hilang setiap aplikasi dijalankan.** Constructor `Database` menjalankan `DROP TABLE IF EXISTS` pada seluruh tabel sebelum membuatnya kembali. Ini praktis saat pengembangan, tetapi sebelum aplikasi dipakai sungguhan, ganti dengan `CREATE TABLE IF NOT EXISTS` agar data tidak terhapus.
2. **Password disimpan sebagai teks biasa.** Kolom `kasir.password` sebaiknya menyimpan hash (misalnya `bcrypt` atau `hashlib` dengan salt), bukan password asli.
3. **Foreign key belum dipaksa.** SQLite tidak menegakkan foreign key secara default. Untuk mengaktifkannya, jalankan `PRAGMA foreign_keys = ON;` setiap kali membuka koneksi.
4. **Tanggal disimpan sebagai TEXT.** SQLite tidak punya tipe tanggal; gunakan format konsisten seperti ISO 8601 (`YYYY-MM-DD HH:MM:SS`) agar mudah diurutkan dan difilter.