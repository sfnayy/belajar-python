nama = input("Masukkan nama Anda: ")
tahun_lahir = int(input("Masukkan tahun lahir Anda: "))
saku_harian = int(input("Masukkan jumlah uang saku harian Anda: "))

umur = 2026 - tahun_lahir
total_saku = saku_harian * 30

print(f"Halo {nama}, tahun 2026 ini umurmu {umur} tahun. Total uang saku sebulan mu adalah Rp {total_saku}.")