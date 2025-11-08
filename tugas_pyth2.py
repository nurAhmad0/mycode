print("wowowowwoo")
datahewan = pd.DataFrame(['ayam','badak','sapi','semut'])
# datahewan
print(datahewan)

data = {
    "Nama": ["Ani", "Budi", "Citra"],
    "Umur": [20, 21, 19],
    "Nilai": [85, 90, 88]
}
df = pd.DataFrame(data)
print(df)



import pandas as pd
#nama = osama nur mohamad
#nim = 2091
#kelas = f
def cek_NIM(cek_NIM): #mengecek nim harus menggunakan angka semua dan harus 12
    simbol_NIM =['!','@','#','$','%','^','&','*','(',')',',',' ']
    while True:
        if any(i in cek_NIM for i in simbol_NIM):
            print('NIM salah masukkan lagi')
            cek_NIM = input('masukkan NIM mahasiswa: ')
            continue
        if cek_NIM.isdigit() == False:
            print('NIM salah masukkan lagi')
            cek_NIM = input('masukkan NIM mahasiswa: ')
            continue
        if len(cek_NIM) != 12 :
            print('NIM salah masukkan lagi')
            cek_NIM = input('masukkan NIM mahasiswa: ')
            continue
        break
    return cek_NIM

def cek_nama(cek_NAMA): #mengecek nama tidak boleh ada simbola dan angka
    simbol =['!','@','#','$','%','^','&','*','(',')','1','2','3','4','5','6','7','8','9','0',',']
    while True:
        if any(s in cek_NAMA for s in simbol):
            print('nama tidak sesuai')
            cek_NAMA = input('masukkan NAMA mahasiswa: ')
            continue
        break
    cek_NAMA = cek_NAMA.upper()
    return cek_NAMA
def cek_PS(cek_PS): #mengecek program studi tidak boleh selain TI/SI/IF
    while True:
        if cek_PS == "TI" or cek_PS == "SI" or cek_PS == "IF":
            break
        else:
            print('PROGRAM STUDI anda salah')
            cek_PS = input('masukkan PROGRAM STUDI mahasiswa(TI/SI/IF): ')
    return cek_PS

def tampil_data(): #menampilkan data csv dengan pandas
    namafile = pd.read_csv('mahasiswaa.csv')
    print(namafile)
def tambah_data(): #menambahkan data yang baru kedalam data yang sudah ada
    data_NIM = input('masukkan NIM mahasiswa: ')
    data_NIM = cek_NIM(data_NIM)
    data_NAMA = input('masukkan NAMA mahasiswa: ')
    data_NAMA = data_NAMA.upper()
    data_NAMA = cek_nama(data_NAMA)
    data_PS = input('masukkan PROGRAM STUDI mahasiswa(TI/SI/IF): ')
    data_PS = cek_PS(data_PS)
    data_tambah = pd.read_csv('mahasiswaa.csv') #ini pakai list
    data_tambah.loc[len(data_tambah)] = [data_NIM, data_NAMA, data_PS]
    data_tambah.to_csv("mahasiswaa.csv", mode='w', index=False)

def ubah_nilai(): #mengubah nilai yang sudah ada
    namafile = pd.read_csv('mahasiswaa.csv') # menampilkan data pandas
    print(namafile)
    print('\n','='*58)
    baris_data = int(input('masukkan baris yang ingin di ubah: ')) #memasukkan baris yang ingin diubah
    namafile = pd.read_csv('mahasiswaa.csv')
    jumlah_baris = len(namafile)
    if baris_data not in range(jumlah_baris): #jaga jaga kalau input melebihi baris data yang ada
        while True:
            print('baris yanng anda inputkan salah')
            baris_data = int(input('masukkan baris yang ingin di ubah: '))
            namafile = pd.read_csv('mahasiswaa.csv')
            jumlah_baris = len(namafile)
            if baris_data in range(jumlah_baris):
                 break
    print('\n','='*58)
    print("""
    +--------------------------------------+
    |'masukkan nama kolom yang ingin diubah|
    | (0) NIM                              |
    | (1) NAMA                             |
    | (2) PROGRAM STUDI                    |
    +--------------------------------------+
    """)
    kolom_data = int(input("masukkan menu baris: "))
    if kolom_data not in range(3):
        while True:
            print("menu baris yang anda masukkan salah")
            kolom_data = int(input("masukkan menu baris"))
            if kolom_data in range(3):
                break
    if kolom_data == 0:
        kolom_data = "NIM" 
    elif kolom_data == 1:
        kolom_data = "NAMA" 
    elif kolom_data == 2:
        kolom_data = "PROGRAM STUDI" 
    print('\n','='*58)
    kata_baru = input("masukkan data baru: ") #masukkan data baru
    if kolom_data == "NIM":
        kata_baru = cek_NIM(kata_baru)
    elif kolom_data == "NAMA":
        kata_baru = cek_nama(kata_baru)
    else:
        kata_baru = cek_PS(kata_baru)
    kata_besar = kata_baru.upper()
    namafile = pd.read_csv('mahasiswaa.csv')
    namafile.at[baris_data, kolom_data] = kata_besar
    namafile.to_csv('mahasiswaa.csv', index=False)
    print('\n','='*58)
    namafile = pd.read_csv('mahasiswaa.csv')
    print(namafile)

def hapus_DATA(): #hapus data yang sudah ada
    data_hapus = int(input('masukkan baris data yang mau dihapus: '))
    namafile = pd.read_csv('mahasiswaa.csv')
    jumlah_baris = len(namafile)
    if data_hapus not in range(jumlah_baris): #jaga jaga kalau input melebihi baris data yang ada
        while True:
            print('baris yanng anda inputkan salah')
            data_hapus = int(input('masukkan baris yang mau dihapus: '))
            namafile = pd.read_csv('mahasiswaa.csv')
            jumlah_baris = len(namafile)
            if data_hapus in range(jumlah_baris):
                 break
    namafile = pd.read_csv('mahasiswaa.csv')
    namafile = namafile.drop(data_hapus)
    namafile.to_csv("mahasiswaa.csv", index=False)

while True: #menu apa saja yang dapat dijalankan
    print('+'+'-'*26+'+')
    print('|','(1).menampilkan data csv','|')
    print('|','(2).menambahkan data csv','|')
    print('|','(3).mengubah data csv','  ','|')
    print('|','(4).hapus data csv','     ','|')
    print('+'+'-'*26+'+')
    
    perintah = input("masukkann menu yang mana: ")
    print('\n','='*58)
    if perintah == "1":
        tampil_data()
        print('\n','='*58)
    elif perintah == "2":
        tambah_data()
        tampil_data()
        print('\n','='*58)
    elif perintah == "3":
        ubah_nilai()
        print('\n','='*58)
    elif perintah == "4":
        tampil_data()
        hapus_DATA()
        tampil_data()
        print('\n','='*58)
    



    # data_tambah = pd.read_csv('mahasiswaa.csv')
    # data_tambah.loc[len(data_tambah)] = [data_NIM, data_NAMA, data_PS]





