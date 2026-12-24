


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
# ================= MODUL 3 (AMEL) =================
class AmelNodeItem:
    def __init__(self, kode, nama, kategori, harga, jumlah):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.jumlah = jumlah
        self.next = None


class AmelStackPesanan:
    def __init__(self):
        self.top = None

    def amel_push(self, item):
        item.next = self.top
        self.top = item

    def amel_pop(self):
        if self.top is None:
            return None
        item = self.top
        self.top = item.next
        item.next = None
        return item

    def amel_total(self):
        total = 0
        p = self.top
        while p is not None:
            total += p.harga * p.jumlah
            p = p.next
        return total

    def amel_ambil_semua(self):
        # pindahkan isi stack ke linked list sesuai urutan input
        kepala = None
        item = self.amel_pop()
        while item is not None:
            item.next = kepala
            kepala = item
            item = self.amel_pop()
        return kepala

class AmelNodeStruk:
    def __init__(self, nomor, items, total):
        self.nomor = nomor
        self.items = items
        self.total = total
        self.prev = None
        self.next = None

    def amel_teks(self):
        teks = f"Struk #{self.nomor}\n"
        p = self.items
        while p is not None:
            teks += f"  {p.nama} x{p.jumlah} = Rp{p.harga * p.jumlah:,}\n"
            p = p.next
        return teks + f"  TOTAL: Rp{self.total:,}"

class AmelRiwayatDLL:
    def __init__(self):
        self.head = None
        self.tail = None

    def amel_simpan(self, struk):
        if self.head is None:
            self.head = self.tail = struk
        else:
            struk.prev = self.tail
            self.tail.next = struk
            self.tail = struk

    def amel_navigasi(self):
        p = self.tail
        if p is None:
            print("Belum ada struk.")
            return
        while True:
            print("\n" + p.amel_teks())
            pilih = input("[p] sebelumnya, [n] berikutnya, [k] kembali: ").lower()
            if pilih == "k":
                return
            elif pilih == "p" and p.prev is not None:
                p = p.prev
            elif pilih == "n" and p.next is not None:
                p = p.next
            else:
                print("Sudah di ujung atau pilihan salah.")

# ================= MODUL 2 (NIAR) =================
class NiarNodeAntrean:
    def __init__(self, nomor, items):
        self.nomor = nomor
        self.items = items
        self.next = None

    def Niar_hanya_minuman(self):
        p = self.items
        while p is not None:
            if p.kategori != "Minuman":
                return False
            p = p.next
        return True

    def Niar_teks(self):
        jenis = "PRIORITAS" if self.Niar_hanya_minuman() else "Biasa"
        teks = f"Pesanan #{self.nomor} ({jenis}):"
        p = self.items
        while p is not None:
            teks += f" {p.nama} x{p.jumlah};"
            p = p.next
        return teks      

class NiarAntreanDapur:
    def __init__(self):
        self.head = None
        self.tail = None

    def Niar_enqueue(self, baru):
        if self.head is None:
            self.head = self.tail = baru
        elif not baru.Niar_hanya_minuman():
            self.tail.next = baru
            self.tail = baru
        elif not self.head.Niar_hanya_minuman():
            baru.next = self.head
            self.head = baru
        else:
            p = self.head
            while p.next is not None and p.next.Niar_hanya_minuman():
                p = p.next
            baru.next = p.next
            p.next = baru
            if baru.next is None:
                self.tail = baru

    def Niar_dequeue(self):
        if self.head is None:
            return None
        keluar = self.head
        self.head = keluar.next
        if self.head is None:
            self.tail = None
        keluar.next = None
        return keluar

    def Niar_peek(self):
        return self.head

    def Niar_tampilkan_antrean(self):
        if self.head is None:
            print("Antrean kosong.")
        p = self.head
        while p is not None:
            print(p.Niar_teks())
            p = p.next

# ================= MODUL 4 (IFA) =================
class IfaNodeData:
    def __init__(self, data):
        self.data = data
        self.next = None


class IfaPengurut:
    def ifa_selection_sort(self, head, ambil_nilai):
        posisi = head
        while posisi is not None:
            terbesar = posisi
            p = posisi.next
            while p is not None:
                if ambil_nilai(p.data) > ambil_nilai(terbesar.data):
                    terbesar = p
                p = p.next
            posisi.data, terbesar.data = terbesar.data, posisi.data   # swap
            posisi = posisi.next
        return head

    def ifa_salin(self, sumber):
        # salinan agar urutan data asli tidak berubah
        head = tail = None
        while sumber is not None:
            baru = IfaNodeData(sumber)
            if head is None:
                head = tail = baru
            else:
                tail.next = baru
                tail = baru
            sumber = sumber.next
        return head      
        
    def ifa_menu_stok_terbanyak(self, katalog):
        p = self.ifa_selection_sort(self.ifa_salin(katalog.head), lambda m: m.stok)
        print("\nMenu berdasarkan stok terbanyak:")
        while p is not None:
            print(f"{p.data.nama} - {p.data.stok} porsi")
            p = p.next

    def ifa_tutup_kasir(self, riwayat):
        p = self.ifa_selection_sort(self.ifa_salin(riwayat.head), lambda s: s.total)
        teks = "LAPORAN WARKOP WALIKOTA (Omzet Terbesar)\n\n"
        omzet = 0
        while p is not None:
            teks += p.data.amel_teks() + "\n\n"
            omzet += p.data.total
            p = p.next
        teks += f"TOTAL OMZET: Rp{omzet:,}\n"
        with open("laporan_warkop_walikota.txt", "w", encoding="utf-8") as berkas:
            berkas.write(teks)
        print("\n" + teks)