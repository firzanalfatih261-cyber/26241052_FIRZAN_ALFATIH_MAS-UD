# Tugas UAS

print("===========Masukkan Data===========")

# 1. Variabel
# 2. Input data dari pengguna
nama = input("Masukkan Nama :")
nim = input("Masukkan NIM  :")

print("-----------------------------------")

nilai_tugas = float(input("Masukkan Nilai Tugas :"))
nilai_uts = float(input("Masukkan Nilai UTS   :"))
nilai_uas = float(input("Masukkan Nilai UAS   :"))
kehadiran = float(input("Masukkan Kehadiran   :"))

# 3. Operasi aritmatika
total_nilai = nilai_tugas + nilai_uts + nilai_uas
rata_rata = total_nilai / 3

# 4. komparasi
nilai_cukup = rata_rata >= 75
nilai_tinggi = rata_rata >= 85

# 5.Logika Bolean
lulus = nilai_cukup and kehadiran >= 70
tidak_lulus = not lulus

# 6.IF, ELIF, dan ELSE
if rata_rata >= 85 :
    grade = "A"
    keterangan = "Sangat Baik"
elif rata_rata >= 75 :
    grade = "B"
    keterangan = "Baik"
elif rata_rata >= 65 :
    grade = "C"
    keterangan = "cukup"
else :
    grade = "D"
    keterangan = "kurang"

# 7.status kelulusan
if lulus :
    status = "LULUS" 
else :
    status = "TIDAK LULUS"

# 8. Menampilkan Hasil
print("==========Hasil Penilitian==========")

print("Nama        :", nama)
print("NIM         :", nim)
print("Nilai Tugas :", nilai_tugas)
print("Nilai UTS   :", nilai_uts)
print("Nilai UAS   :", nilai_uas)
print("Kehadiran   :", f"{kehadiran}%")

print("------------------------------------")

print("Total Nilai :", total_nilai)
print("Rata-Rata   :", rata_rata)
print("grade       :", grade)
print("Keterangan  :", keterangan)
print("Status      :", status)

print("===========Program Selesai==========")