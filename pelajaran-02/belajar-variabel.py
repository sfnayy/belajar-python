# Variabel adalah tempat untuk menyimpan data
nama = "Sofyan Adiel"
umur = 21
print(nama)
print(umur)

# 4 tipe data dasar
nama = "Sofyan Adiel" # Str atau string(teks), selalu pakai tanda kutip
umur = 21 # int atau integer(bilangan bulat)
tinggi = 173.5 # float (bilangan desimal), pakai titik bukan koma
mahasiswa = True # bool atau boolean (benar/salah), hanya ada 2 nilai yaitu True dan False
print(type(tinggi)) # type() untuk mengetahui tipe data dari sebuah variabel

# operator aritmatika
a = 17
b = 5
print(a + b) # penjumlahan
print(a - b) # pengurangan
print(a * b) # perkalian
print(a / b) # pembagian biasa, hasilnya float
print(a // b) # pembagian bulat(dibulatkan ke bawah)
print(a % b) # sisa bagi
print(a ** b) # pangkat

# f-string: menggabungkan teks dan variable
print(f"Halo, aku {nama}, dan umurku {umur} tahun") # huruf f sebelum tanda kutip membuat isi {...} diganti dengan nilai variable

# input(): menerima input dari user
nama = input("Siapa namamu?")
print(f"Halo {nama}, selamat datang di dunia coding!")
# input() selalu menghasilkan string, walaupun yang diketik angka.