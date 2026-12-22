


# ================= MODUL 1 (ANDI) =================
class AndiNodeMenu:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None

class AndiMenuLinkedList:
    def __init__(self):
        self.head = None

    def andi_cari(self, kode):
        p = self.head
        while p is not None and p.kode != kode:
            p = p.next
        return p

    def andi_tambah_menu(self, baru):
        if self.head is None:
            self.head = baru
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = baru
