# ==========================================================
# WARKOP WALIKOTA - KELOMPOK 2
# Pembagian modul (ganti Andi/Budi/Citra/Dodi dengan nama panggilan):
#   Andi  : Modul 1 - Singly Linked List katalog menu
#   Budi  : Modul 2 - Priority Queue dapur + menu utama
#   Citra : Modul 3 - Stack Undo + Doubly Linked List riwayat
#   Dodi  : Modul 4 - Selection Sort + laporan file
# ==========================================================


# ================= MODUL 1 (ANDI) =================
class AndiNodeMenu:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None