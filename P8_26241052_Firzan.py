print("========Masukkan Data========")

nama = input("Masukkan Nama :")
nim = input("Masukkan NIM  :")
dua_digit = nim[-2:]
angka = int(dua_digit)

print("=========Analisis NIM=========")

print("Nama            :", nama.title())
print("NIM             :", nim)
print("Dua Digit Akhir :", dua_digit)

# Todo 1
if angka % 2 == 0:
    jenis_bilangan = "genap"
else:
    jenis_bilangan = "ganjil"
print("Jenis Bilangan  :", jenis_bilangan)

#Todo 2
if angka >= 50:
    kategori_angka = "lebih dari 50"
else:
    kategori_angka = "kurang  dari 50"
print("Kategori Angka  :", kategori_angka)

print("=============================")