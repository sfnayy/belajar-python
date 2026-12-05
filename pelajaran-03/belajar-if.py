# Operator perbandingan: hasilnya selalu True atau False
umur = 21
print(umur > 17) # lebihh dari
print(umur < 17) # kurang dari
print(umur >= 21) # lebih dari sama dengan
print(umur <= 20) # kurang dari sama dengan
print(umur == 21) # sama dengan
print(umur != 21) # tidak sama dengan
# perbedaan = artinya menyimpan sedangkan == artinya membandingkan

# if: menjalankan kode jika kondisi bernilai benar / True
umur = int(input("Masukkan umur: "))
if umur >= 17:
    print("Anda boleh membuat KTP")
print("Program selesai")
# tanda titik dua (:) menandakan awal dari blok kode yang akan dijalankan jika kondisi bernilai True
# indentasi (spasi) menandakan batas awal dan akhir dari blok kode yang akan dijalankan jika kondisi bernilai True

# else: kalau kondisi nya salah
if umur >= 17:
    print("Anda boleh membuat KTP")
else:
    print("Anda belum boleh membuat KTP")

# elif: banyak pilihan atau kondisi
suhu = int(input("Masukkan suhu: "))
if suhu > 32:
    print("Cuaca panas")
elif suhu > 25:
    print("Cuaca hangat")
else:
    print("Cuaca dingin")

# operator logika; and, or, not
punya_ktp = True
umur = 19
if umur >= 17 and punya_ktp:
    print("Anda boleh ikut pemilu")
# and bernilai benar jika semua kondisi bernilai benar
# or bernilai benar jika salah satu kondisi bernilai benar
# not bernilai benar jika kondisi bernilai salah
