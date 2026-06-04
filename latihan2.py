# 1. Mendefinisikan Fungsi
def hitung_pajak(harga_barang):
    pajak = harga_barang * 0.11  # PPN 11%
    return pajak
def hitung_diskon(harga_barang, persen_diskon):
    diskon = harga_barang * (persen_diskon / 100)
    return diskon

# 2. Menggunakan Fungsi
laptop = 100000
pajak_laptop = hitung_pajak(laptop)
diskon_laptop = hitung_diskon(laptop, 0.2)

print(f"Harga laptop: Rp {laptop}")
print(f"Pajak PPN 11%: Rp {pajak_laptop}")
print(f"Diskon 10%: Rp {diskon_laptop}")
print(f"Total Bayar: Rp {laptop + pajak_laptop - diskon_laptop}")

# Membuat List Siswa
rpl_class = ["Budi", "Siti", "Andi"]

# Menambah siswa baru di akhir list
rpl_class.append("Dewi")

# Menghapus siswa pertama (Budi)
rpl_class.pop(0)

print(f"Daftar Siswa Sekarang: {rpl_class}")
print(f"Jumlah Siswa: {len(rpl_class)}")

# Membuat data HP dengan Dictionary
handphone = {
    "merk": "Samsung",
    "model": "S23 Ultra",
    "ram": "12GB",
    "stok": 5,
    "warna": "Phantom Black",
}

# Mengakses data 
print(f"Smartphone: {handphone['merk']} {handphone['model']} dengan RAM {handphone['ram']} tersedia sebanyak {handphone['stok']} unit. dengan warna {handphone['warna']}.")

# Mengupdate stok
handphone["stok"] = 5  

# Inisialisasi list inventaris kosong
inventaris = []

# Fungsi untuk menambahkan alat ke inventaris
def tambah_alat(nama, jumlah):
    """
    Menambahkan data alat dalam bentuk dictionary ke list inventaris
    
    Args:
        nama (str): Nama alat
        jumlah (int): Jumlah alat
    """
    alat = {
        "nama": nama,
        "jumlah": jumlah
    }
    inventaris.append(alat)
    print(f"✓ Berhasil menambahkan {jumlah} {nama} ke inventaris")

# Menambahkan 3 alat ke inventaris
tambah_alat("Keyboard", 15)
tambah_alat("Mouse", 20)
tambah_alat("Monitor", 10)

# Menampilkan hasil inventaris
print("\n=== DAFTAR INVENTARIS LAB RPL ===")
print(f"Total alat: {len(inventaris)} jenis")
print("-" * 40)
for i, alat in enumerate(inventaris, 1):
    print(f"{i}. {alat['nama']:15} : {alat['jumlah']} unit")