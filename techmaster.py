from abc import ABC, abstractmethod

class BarangElektronik(ABC):
    def __init__(self, nama, stok, harga_dasar):
        self.nama = nama
        self.__stok = 0        
        self.__harga_dasar = harga_dasar 

        self.tambah_stok(stok)

    def get_stok(self):
        return self.__stok

    def get_harga_dasar(self):
        return self.__harga_dasar

    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
            return False
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")
            return True

    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass


class Laptop(BarangElektronik):
    def __init__(self, nama, stok, harga_dasar, processor):
        super().__init__(nama, stok, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.10
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f" Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak(10%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak = self.get_harga_dasar() * 0.10
        return (self.get_harga_dasar() + pajak) * jumlah


class Smartphone(BarangElektronik):
    def __init__(self, nama, stok, harga_dasar, kamera):
        super().__init__(nama, stok, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.05
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f" Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak(5%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak = self.get_harga_dasar() * 0.05
        return (self.get_harga_dasar() + pajak) * jumlah


def proses_transaksi(daftar_belanja):
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0
    
    for i, pesanan in enumerate(daftar_belanja, 1):
        produk = pesanan['item']
        jumlah_beli = pesanan['qty']

        print(f"{i}. ", end="")
        produk.tampilkan_detail()

        subtotal = produk.hitung_harga_total(jumlah_beli)
        print(f" Beli: {jumlah_beli} unit | Subtotal: Rp {subtotal:,.0f}")
        
        total_tagihan += subtotal
        
    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")

print("--- SETUP DATA ---")
laptop_baru = Laptop("ROG Zephyrus", 10, 20000000, "Ryzen 9")
hp_baru = Smartphone("iPhone 13", 0, 15000000, "12MP")

hp_baru.tambah_stok(-5) 

hp_baru.tambah_stok(20)

keranjang_user = [
    {"item": laptop_baru, "qty": 2},
    {"item": hp_baru, "qty": 1}
]

proses_transaksi(keranjang_user)