# Mendefinisikan variabel
nama = "Aiko Zafira Meisya" # Tipe: String
harga = 500000             # Tipe: Integer
diskon = 0.1               # Tipe: Float
tersedia = True            # Tipe: Boolean
umur = 15;                # Tipe: NoneType

# Menampilkan Output
print("Nama:", nama)
print("Harga Asli:", harga)
print("Tipe Harga:", type(harga))
print("Umur", umur)

# Mengambil input dari user
tahun_lahir = input("Masukkan tahun lahir Anda: ")
tahun_sekarang = 2026

# Menghitung Usia
usia = tahun_sekarang - int(tahun_lahir)

print("Wah, di tahun 2026 ini usia kamu adalah:", usia, "tahun!")

#print menggunakan f-string
print(f"Wah, di tahun 2026 ini usia kamu adalah: {usia} tahun!")

#Kalkulator belanja sederhana
nama_barang = input("Masukkan nama barang: ")
harga_barang = int(input("Masukkan harga barang: "))
jumlah_barang = int(input("Masukkan jumlah barang: "))
print("Masukkan nama barang:", nama_barang)
print("Masukkan harga barang:", harga_barang)
print("Masukkan jumlah barang:", jumlah_barang)
total_harga = harga_barang * jumlah_barang
print("Kamu membeli", jumlah_barang, "buah", nama_barang, "dengan total harga:", total_harga)

#Sistem Invoice Penjualan Digital
nama_barang = input("Masukkan nama barang: ")
harga_satuan = float(input("Masukkan harga satuan barang: "))
jumlah_beli = int(input("Masukkan jumlah barang yang dibeli: "))
presentase_diskon = float(input("Masukkan persentase diskon (misal 0.1 untuk 10%): "))

# Sistem Invoice Penjualan Digital
# Untuk toko perangkat keras komputer

def main():
    print("=== SISTEM INVOICE PENJUALAN DIGITAL ===\n")
    
    # Input data barang
    nama_barang = input("Masukkan nama barang: ")
    harga_satuan = float(input("Masukkan harga satuan: "))
    jumlah_beli = int(input("Masukkan jumlah beli: "))
    persen_diskon = 10  # Diskon statis 10%

    # Proses perhitungan
    subtotal = harga_satuan * jumlah_beli
    potongan_harga = subtotal * (persen_diskon / 100)
    total_sebelum_pajak = subtotal - potongan_harga
    pajak_ppn = total_sebelum_pajak * 0.11  # PPN 11%
    total_akhir = total_sebelum_pajak + pajak_ppn

    # Output struk belanja menggunakan F-String
    print("\n" + "="*40)
    print("           STRUK BELANJA")
    print("="*40)
    print(f"Nama Barang        : {nama_barang}")
    print(f"Harga Satuan       : Rp {harga_satuan:,.2f}")
    print(f"Jumlah Beli        : {jumlah_beli} pcs")
    print(f"Subtotal           : Rp {subtotal:,.2f}")
    print(f"Diskon ({persen_diskon}%)        : Rp {potongan_harga:,.2f}")
    print(f"Total Sebelum PPN  : Rp {total_sebelum_pajak:,.2f}")
    print(f"PPN 11%            : Rp {pajak_ppn:,.2f}")
    print("-"*40)
    print(f"TOTAL AKHIR        : Rp {total_akhir:,.2f}")
    print("="*40)
    print("Terima kasih telah berbelanja!")
    print("Tanggal: 20 Januari 2026")

if __name__ == "__main__":
    main()