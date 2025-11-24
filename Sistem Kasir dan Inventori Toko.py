inventori = {
    "Laptop": {"harga": 7000000, "stok": 5},
    "Mouse": {"harga": 150000, "stok": 10},
    "Keyboard": {"harga": 250000, "stok": 7}
}
def tampilkan_inventori():
    print("Daftar Barang dan Stok:")
    for barang, info in inventori.items():
        print(f"{barang}: Harga Rp{info['harga']}, Stok {info['stok']}")
def hitung_total(pembelian):
    total = 0
    for barang, jumlah in pembelian.items():
        if barang in inventori and inventori[barang]["stok"] >= jumlah:
            total += inventori[barang]["harga"] * jumlah
        else:
            print(f"Stok {barang} tidak cukup atau barang tidak ada.")
            return 0
    if total > 5000000:
        total *= 0.9
        print("Diskon 10% diterapkan.")
    return total
def update_stok(pembelian):
    for barang, jumlah in pembelian.items():
        if barang in inventori:
            inventori[barang]["stok"] -= jumlah
tampilkan_inventori()
pembelian = {}
while True:
    barang = input("Masukkan nama barang (atau 'selesai' untuk selesai): ")
    if barang.lower() == 'selesai':
        break
    jumlah = int(input(f"Masukkan jumlah {barang}: "))
    pembelian[barang] = jumlah
total = hitung_total(pembelian)
if total > 0:
    print(f"Total harga: Rp{total}")
    update_stok(pembelian)
    print("Stok telah diperbarui.")
    tampilkan_inventori()