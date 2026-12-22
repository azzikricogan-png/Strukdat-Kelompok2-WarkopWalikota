


# ================= MODUL 1 (ZIKRI) =================
class ZikriNodeMenu:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None

class ZikriMenuLinkedList:
    def __init__(self):
        self.head = None

    def zikri_cari(self, kode):
        p = self.head
        while p is not None and p.kode != kode:
            p = p.next
        return p

    def zikri_tambah_menu(self, baru):
        if self.head is None:
            self.head = baru
            return
        p = self.head
        while p.next is not None:
            p = p.next
        p.next = baru

    def zikri_insert_after(self, kode_acuan, baru):
        acuan = self.zikri_cari(kode_acuan)
        if acuan is None or self.zikri_cari(baru.kode) is not None:
            return False
        baru.next = acuan.next      # 1. sambungkan ke node sesudahnya
        acuan.next = baru           # 2. acuan menunjuk node baru
        return True

    def zikri_tampilkan(self):
        print("\nKode | Nama | Kategori | Harga | Stok")
        p = self.head
        while p is not None:
            print(f"{p.kode} | {p.nama} | {p.kategori} | Rp{p.harga:,} | {p.stok}")
            p = p.next
