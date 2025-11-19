# Buat list kosong untuk menginputkan data pelanggan
data_pelanggan = []

# Input Jumlah pelanggan
n = int(input("Masukkan Jumlah Pelanggan :"))

# Input data pelanggan
for i in range(n):
    print(f"\nData Pelanggan ke-{i+1}")
    jenis = input("Nama Barang (Beras/Gula/Minyak Goreng) : ")
    jumlah = int(input("Jumlah Barang yang dibeli : "))

    # Menentukan harga jenis barang
    if jenis == "Beras":
        harga = 12000
    elif jenis == "Gula":
        harga = 10000
    elif jenis == "Minyak Goreng":
        harga = 15000
    else:
        harga = 0
        print("Barang tidak ditemukan")

    # Mencari total harga barang
    total = harga * jumlah

    # Menyimpan data ke list
    data_pelanggan.append([jenis, jumlah, harga, total])

# Menampilkan data pelanggan yang telah diinputkan
print("\nData Pembelian Toko Sembako\n")

for p in data_pelanggan:
    print(f"Nama barang yang dibeli : {p[0]}")
    print(f"Jumlah barang yang dibeli : {p[1]}")
    print(f"Harga barang : Rp {p[2]:,}")
    print(f"Total harga yang dibayar : Rp {p[3]:,}\n")