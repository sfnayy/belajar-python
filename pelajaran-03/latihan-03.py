# konverter nilai kuliah
nilai = int(input("Masukkan nilai kuliah (0-100): "))
# A = 85 keatas, B = 70-84, C = 55-69, D = 40-54, E = dibawah 40, dibawah 0 atau diatas 100 = nilai tidak valid
if nilai < 0 or nilai > 100:
    print("Nilai tidak valid")
elif nilai >= 85:
    print("Nilai anda A")
elif nilai >= 70:
    print("Nilai anda B")
elif nilai >= 55:
    print("Nilai anda C")
elif nilai >= 40:
    print("Nilai anda D")
else:
    print("Nilai anda E")