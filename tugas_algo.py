print("-"*20+"pertanyaan no 1"+"-"*20)
produk = {
 "Iphone 20": 20000,
 "Macbook Air M4": 40000,
 "Sosis Kanzler": 35000
}
jumlah = 0
pesanan = []
while True:
    barang = input("masukan barang yang ingin dibeli :(Iphone 20/Macbook Air M4/Sosis Kanzler)")
    banyak = int(input("masukan berapa banyak barang yangg ingin dibeli: )"))
    jumlah = produk[barang] * banyak + jumlah
    banyak_pesanan = f"{barang}x{banyak} = {produk[barang] * banyak}"
    pesanan.append(banyak_pesanan)
    nanya = input("apakah massih ada lagi? (y/n)")
    if nanya == "n":
        break
    
    
banyaknya_pesanan = len(pesanan)  
print("===== STRUK BELANJA =====")
for i in range(banyaknya_pesanan):
    print(f'{pesanan[i]}')
print(f"""
-----------------------------
Subtotal : Rp{jumlah}
PPN (12%): Rp{int(jumlah*0.12)}
Ongkir : Rp10000
-----------------------------
Total Bayar: Rp{int((jumlah*1.12+10000))}
Terima kasih telah berbelanja di toko Kholish!
      """)


print("-"*20+"pertanyaan no 2"+"-"*20)
daftar_uang = []
while True:
    print(f"jumlah uang yang ditabung setiap hari {daftar_uang}")
    daftar_tabungan = int(input("masukkan jumlah uang yanng ingin di tabung: "))
    daftar_uang.append(daftar_tabungan)
    banyaknya_data = len(daftar_uang)
    jumlah_tabungan = 0
    jumlah_uang = []
    for i in range(banyaknya_data):
        jumlah_tabungan = jumlah_tabungan + daftar_uang[i]
        jumlah_uang.append(jumlah_tabungan)
    print(f"jumlah total tabungan setiap hari {jumlah_uang}")
    kondisi = input("apakah kamu ingin mengisi tabungan hari ini? (y/n)")
    if kondisi == "n":
        break



print("-"*20+"pertanyaan no 3"+"-"*20)
jumlah_siswa = int(input("jumlah siswa: "))
daftar_siswa = []
daftar_nama = []
daftar_rata_rata = []
for i in range(jumlah_siswa):
    nama_siswa = input("nama siswa: ")
    nilaima = int(input("Nilai Matematika (0-100): "))
    nilaifi = int(input("Nilai Fisika (0-100): "))
    nilaiki = int(input("Nilai Kimia (0-100): "))
    nilaibi = int(input("Nilai Biologi (0-100): "))
    rata_rata = (nilaima + nilaifi + nilaiki + nilaibi)/4
    data_siswa = f"""
    Masukkan data untuk Siswa ke-{i+1}:
    Nama: {nama_siswa}
    Nilai Matematika: {nilaima}
    Nilai Fisika: {nilaifi}
    Nilai Kimia: {nilaiki}
    Nilai Biologi: {nilaibi}
    """
    daftar_siswa.append(data_siswa)
    daftar_nama.append(nama_siswa)
    daftar_rata_rata.append(rata_rata)

print(f"""
 ===== PROGRAM SISTEM NILAI RAPOR =====
Masukkan jumlah siswa: {jumlah_siswa}
""")
for a in range(jumlah_siswa):
         print(daftar_siswa[a])
print("===== HASIL RATA-RATA NILAI =====")
for r in range(jumlah_siswa):
        print(f"{daftar_nama[r]}: {daftar_rata_rata[r]}")

 

========================================================================================================================================================
print("-"*5 + "Soal 1" + "-"*5)
sebuahString = "glegandaloblkasf"
nama_f = sebuahString[-1]
nama_l = sebuahString[1]
nama_a = sebuahString[-3]
nama_g = sebuahString[0]
print("Output : " + nama_f + nama_l + nama_a + nama_g)


print("-"*5 + "Soal 2" + "-"*5)
a = []
b = [3,4,5,6,7,8,9,10]
c = [1,2,3,4,5,6,7,8]
a.extend(b)
a.extend(c)
a.sort()
hasil = set(a)
print("Output :",hasil)


print("-"*5 + "Soal 2" + "-"*5)
dataAsprak = ["sebuah adit", "king kholis", "paduka wildan", "maharaja fahmi"]
pertama = dataAsprak[0]
kedua = dataAsprak[1]
ketiga = dataAsprak[2]
keempat = dataAsprak[3]
hasil_1 = pertama[::-1]
print("saat ini",hasil_1)
hasil_2 = kedua[::-1]
print("saat ini",hasil_2)
hasil_3 = ketiga[::-1]
print("saat ini",hasil_3)
hasil_4 = keempat[::-1]
print("saat ini",hasil_4)
output = []
output.append(hasil_1)
print("saat ini",output)
output.append(hasil_2)
print("saat ini",output)
output.append(hasil_3)
print("saat ini",output)
output.append(hasil_4)
print(output)




dataAsprak = ["sebuah adit", "king kholis", "paduka wildan", "maharaja fahmi"]
output1 = []
jumlah = len(dataAsprak)

for i in range(jumlah):
    print(i)
    sekarang = dataAsprak[i]
    balik = sekarang[::-1]
    output1.append(balik)
    print(output1)