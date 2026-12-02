# Import all require modules
import sys
import sqlite3
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton


# Database Class
class Database:
  def __init__(self):
    self.conn = sqlite3.connect("sapulsa.sqlite")
    self.cursor = self.conn.cursor()

  def __close_conn(self):
    self.conn.commit()
    self.conn.close()

  def create_tables(self):
    self.cursor.execute("""CREATE TABLE IF NOT EXISTS pelanggan (
    id_pelanggan INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    nama_pelanggan TEXT NOT NULL,
    no_hp TEXT NOT NULL,
    alamat TEXT)""")

    self.cursor.execute("""CREATE TABLE IF NOT EXISTS kasir (
    id_kasir INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    nama_kasir TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL)""")

    self.cursor.execute("""CREATE TABLE IF NOT EXISTS operator (
    id_operator INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    nama_operator TEXT NOT NULL)""")

    self.cursor.execute("""CREATE TABLE IF NOT EXISTS paket (
    id_paket INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    id_operator INTEGER NOT NULL,
    nama_paket TEXT NOT NULL,
    jenis TEXT NOT NULL,
    harga_beli INTEGER NOT NULL,
    harga_jual INTEGER NOT NULL,
    FOREIGN KEY (id_operator) REFERENCES operator(id_operator))""")

    self.cursor.execute("""CREATE TABLE IF NOT EXISTS transaksi (
    id_transaksi TEXT PRIMARY KEY NOT NULL,
    tanggal TEXT NOT NULL,
    id_pelanggan INTEGER NOT NULL,
    id_kasir INTEGER NOT NULL,
    total_bayar INTEGER NOT NULL,
    metode_bayar TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (id_pelanggan) REFERENCES pelanggan(id_pelanggan),
    FOREIGN KEY (id_kasir) REFERENCES kasir(id_kasir))""")

    self.cursor.execute("""CREATE TABLE IF NOT EXISTS detail_transaksi (
    id_detail INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
    id_transaksi TEXT NOT NULL,
    id_paket INTEGER NOT NULL,
    no_tujuan TEXT NOT NULL,
    jumlah INTEGER NOT NULL,
    harga_satuan INTEGER NOT NULL,
    subtotal INTEGER NOT NULL,
    FOREIGN KEY (id_transaksi) REFERENCES transaksi(id_transaksi),
    FOREIGN KEY (id_paket) REFERENCES paket(id_paket))""")

    self.__close_conn()


# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
  def __init__(self):
    super().__init__()

    self.setWindowTitle("SaPulsa")
    button = QPushButton("Press Me!")

    # Set the central widget of the Window.
    self.setCentralWidget(button)


# Execute Event Loop App
if __name__ == "__main__":
  app = QApplication(sys.argv)

  db = Database()
  window = MainWindow()

  db.create_tables()
  
  window.show()
  app.exec()
