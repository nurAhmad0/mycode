pisah_input = input("wowowowowo")
buat_user = pisah_input.split(" ")
banyak = len(buat_user)
huruf_awal = 0
huruf_aw = " "
for i in range(banyak):
    huruf = buat_user[i]

    banyak_huruf = len(huruf)
    if banyak_huruf > huruf_awal:
        huruf_awal = banyak_huruf
        huruf_aw = huruf
print(huruf_aw)
print(huruf_awal)









nominal_tabungan = input("angka")
if nominal_tabungan[0] == '-' or nominal_tabungan == ' ':
    print('eror')
else:
    hasil_akhir = int(nominal_tabungan)
    hasil_tabungan = (hasil_akhir*1.1)+600000000
    tulis = f"saldo anda rp.{hasil_tabungan:,}".replace(',','.')
    print(tulis)











pisah_input = input("wowowowowo")
buat_user = pisah_input.split(" ")
banyak = len(buat_user)
huruf_awal = 0
huruf_aw = " "
for i in range(banyak):
    huruf = buat_user[i]
    banyak_huruf = len(huruf)
    if banyak_huruf > huruf_awal:
        huruf_awal = banyak_huruf
        huruf_aw = huruf
print(huruf_aw)
print(huruf_awal)