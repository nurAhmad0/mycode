print('-'*15+'soal satu'+'-'*15)
jumlah_barang = int(input("jumlah barang yang dibeli: "))
jumlah_harga = 0.0
for i in range(jumlah_barang):
    harga_barang = float(input("harga setiap barang : "))
    jumlah_harga = harga_barang + jumlah_harga
print(f"total biaya : {jumlah_harga}")


print('-'*15+'soal dua'+'-'*15)
menu_makanan = input('nama menu makanan yang dipesan oleh para petualang : ')
liistmenu = menu_makanan.split(' ')
jumlah_data = len(liistmenu)
angka_awal = 0
huruf_awal = "ppppp"
for i in range(jumlah_data):
    if liistmenu[i] != huruf_awal:
        jumlah = liistmenu.count(liistmenu[i])
        if jumlah > angka_awal:
            angka_awal = jumlah
            huruf_awal = liistmenu[i]
print(huruf_awal)


print('-'*15+'soal tiga'+'-'*15)
banyak_data = int(input("jumlah kata yang ditulis: "))
data_list = []
for i in range(banyak_data):
    data_kata = input("kata yang dimasukkan: ")
    data_list.append(data_kata)
print(len(set(data_list)))
banyak_kataP = len(data_list)
kata_unik = []
jumlah_kata_unik = []
for i in range(banyak_kataP):
    if data_list[i] not in kata_unik:
        kata_unik.append(data_list[i])
        jumlah_data_kata = data_list.count(data_list[i])
        jumlah_kata_unik.append(jumlah_data_kata)
print(jumlah_kata_unik)


print('-'*15+'soal empat'+'-'*15)
tinggi_menara = int(input("masukkan tinggi menara: "))
for s in range(tinggi_menara):
    angka_menara = s + 1
    if angka_menara%3 == 0:
        print("#"*angka_menara)
    else:
        print("*"*angka_menara)





print('-'*15+'soal lima'+'-'*15)
jumlah_sandi = int(input("jumlah kata sandi yang akan diuji: "))
sandi_list = []
for i in range(jumlah_sandi):
    data_sandi = input("kata yang dimasukkan: ")
    sandi_list.append(data_sandi)
simpan_sandi = []

banyak_kuat = 0
banyak_sedang = 0
banyak_lemah = 0
banyak_sangat_lemah = 0
simbol_list = ['!','@','#','$','%','^','&','*','(',')']
for i in range(len(sandi_list)):
    nilai_banyak = 0
    nilai_huruf_kecil = 0
    nilai_huruf_besar = 0
    nilai_angka = 0
    nilai_simbol = 0
    cek_panjang = len(sandi_list[i])
    if cek_panjang >= 8:
        nilai_banyak += 2
    for m in range(cek_panjang):
        if nilai_huruf_kecil == 0:
            cek_huruf_kecil = sandi_list[i][m].islower()
            if cek_huruf_kecil == True:
                nilai_huruf_kecil += 1
        if nilai_huruf_besar == 0:
            cek_huruf_besar = sandi_list[i][m].isupper()
            if cek_huruf_besar == True:
                nilai_huruf_besar += 1
        if nilai_angka == 0:
            cek_angka = sandi_list[i][m].isdigit()
            if cek_angka == True:
                nilai_angka += 1
        if nilai_simbol == 0:
            cek_simbol = sandi_list[i][m] in simbol_list
            if cek_simbol == True:
                nilai_simbol += 2
    hasil_poin = nilai_banyak + nilai_huruf_kecil + nilai_huruf_besar + nilai_angka + nilai_simbol
    if hasil_poin >= 6 and hasil_poin <= 7:
        kategori = "kuat"
        banyak_kuat += 1
    elif hasil_poin >= 4 and hasil_poin <= 5:
        kategori = "sedang"
        banyak_sedang += 1
    elif hasil_poin >= 2 and hasil_poin <= 3:
        kategori = "lemah"
        banyak_lemah += 1
    elif hasil_poin >= 0 and hasil_poin <= 1:
        kategori = "sangat lemah"
        banyak_sangat_lemah += 1
    sandi_akhir = f"{sandi_list[i]} - {kategori}"
    simpan_sandi.append(sandi_akhir)
for c in range(len(simpan_sandi)): 
    print(simpan_sandi[c])
print(f"Rekapitulasi:\nKuat: {banyak_kuat}\nSedang: {banyak_sedang}\nLemah: {banyak_lemah}\nSangat Lemah: {banyak_sangat_lemah}")