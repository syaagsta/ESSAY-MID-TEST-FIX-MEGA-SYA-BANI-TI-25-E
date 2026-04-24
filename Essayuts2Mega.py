#Nama : Mega Sya'bani Agustina
#NIM : 20250040098
#Kelas : TI 25 E

 # seorang peternak ayam kampung ingin membuat sistem sederhana untuk mencatat produksi telur
# hariansetiap hari peternak memasukkan : nama kandang (string) jumlah ayam (integer) dan jumlah telur yang dihasilkan(integer)#turan : hitung rerata telur per ayam dan tentukan kategori produktifitasnya.#ika rerata >= 0.8 maka produktivitas tinggi
# 0.5- 0.79maka produktivitas sedang
# 0 maka produktivitas rendah

# SISTEM PENCATATAN PRODUKSI TELUR HARIAN
# Peternak Ayam Kampung

print("=" * 50)
print("SISTEM PENCATATAN PRODUKSI TELUR HARIAN")
print("=" * 50)

# Input data dari peternak
nama_kandang = input("Masukkan Nama Kandang : ")
jumlah_ayam = int(input("Masukkan Jumlah Ayam  : "))
jumlah_telur = int(input("Masukkan Jumlah Telur : "))

print("-" * 50)

# Hitung rerata telur per ayam
rerata = jumlah_telur / jumlah_ayam

# Tentukan kategori produktivitas berdasarkan rerata
if rerata >= 0.8:
    kategori = "Tinggi"
elif rerata >= 0.5:
    kategori = "Sedang"
else:
    kategori = "Rendah"

# Tampilkan hasil
print(f"Nama Kandang         : {nama_kandang}")
print(f"Jumlah Ayam          : {jumlah_ayam} ekor")
print(f"Jumlah Telur         : {jumlah_telur} butir")
print(f"Rerata Telur per Ayam: {rerata:.2f}")
print(f"Kategori Produktivitas: {kategori}")
print("=" * 50)

