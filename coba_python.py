tanggal = input("tanggal")
bulan = input("bulan")
tahun = input("tahun")
tanggal_ind = 0
for i in range(len(tanggal)):
    tanggal_i = int(tanggal[i])
    tanggal_ind = tanggal_i + tanggal_ind
print(tanggal_ind)
tahun_ind = 0
for i in range(len(tahun)):
    tahun_i = int(tahun[i])
    tahun_ind = tahun_i + tahun_ind
    print(tahun_ind)
hasil_bulan = 0
print(tahun_ind)
if bulan[0] == "j":
    hasil_bulan = 1
elif bulan[0] == "f":
    hasil_bulan = 2
elif bulan[0] == "m":
    hasil_bulan = 3
elif bulan[0] == "a":
    hasil_bulan = 4
elif bulan[0] == "m" and len(bulan) == 3:
    hasil_bulan = 5
elif bulan[0] == "j" and len(bulan) == 4:
    hasil_bulan = 6
elif bulan[0] == "j" and bulan[-2] and len(bulan) == 4:
    hasil_bulan = 7
elif bulan[0] == "a" and len(bulan) == 7:
    hasil_bulan = 8
elif bulan[0] == "s":
    hasil_bulan = 9
elif bulan[0] == 'o':
    hasil_bulan = 1
elif bulan[0] == 'n':
    hasil_bulan = 2
else:
    hasil_bulan = 3
print(hasil_bulan)
hasil_akhir = hasil_bulan+tanggal_ind+tahun_ind
print(hasil_akhir+1)