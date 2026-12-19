print("========Masukkan Data========")

nama = input("Masukkan Nama        :")
nim = input("Masukkan NIM         :")
nilai = float(input("Masukkan Nilai Akhir :"))
kehadiran = float(input("Masukkan Kehadiran   :"))

print("========Hasil Akademik========")
# Tugas 1
if nilai >= 85:
    huruf = "A" 
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C" 
else:
    huruf = "D"
# Tugas 2
if nilai >= 70 and kehadiran >= 80:
    status = "lulus"
else:
    status = "tidak lulus"
# Tugas 3
print("Nama        :", nama)
print("NIM         :", nim)
print("Nilai Akhir :", nilai)
print("Kehadiran   :",f"{kehadiran}%")
print("Nilai Huruf :", huruf)
print("Status      :", status)

print("==============================")