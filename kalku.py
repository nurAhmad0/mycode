def kalkulator(angka1, angka2, operasi):
    if operasi == "+":
        hasil = angka1 + angka2
        print(hasil)
        return (hasil)
    elif operasi == "-":
        hasil = angka1 - angka2
        print(hasil)
        return (hasil)
    elif operasi == "*":
        hasil = angka1 * angka2
        print(hasil)
        return (hasil)
    if operasi == "/":
        hasil = angka1 / angka2
        print(hasil)
        return (hasil)

histori = []
while True:
    angka1 = float(input("masukkan angka: "))
    operasi = input("masukkan operasi apa (+,-,*,/): ")
    angka2 = float(input("masukkan angka: "))
    histori.append(kalkulator(angka1, angka2, operasi))
    perintah = input("apakah sudha selesai(y/n): ")
    if perintah == 'y':
        break
print(histori)
