# tugas 7
print("=========Masukkan Data=========")

nama = input("Masukkan Nama:").strip()
nim = input("Masukkan NIM :").strip()

print("=======Manipulasi String=======")

print("Nama kapital :",nama.upper())
print("Nama Title   :",nama.title())
print("Panjang Nama :",len(nama))
print("Huruf Awal   :",nama[0])
print("Huruf Akhir  :",nama[-1])
print("Awal NIM     :",nim[:2])
print("Akhir NIM    :",nim[-2:])
print("NIM Diulang  :",nim * 2)

print("===============================")