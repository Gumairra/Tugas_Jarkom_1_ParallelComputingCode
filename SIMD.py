# simd: Satu perintah untuk banyak data
list_A = [1, 2, 3]
list_B = [10, 20, 30]
hasil = []

print("SIMD Computation - Satu Perintah Banyak Data")
print("Data A:", list_A)
print("Data B:", list_B)
print("Instruksi: Tambah A dan B untuk setiap elemen")
# terjadi serentak (paralel) di hardware
for i in range(len(list_A)):
    hasil.append(list_A[i] + list_B[i]) # Cmn 1 instruksi (tambah)

print(f"\nSIMD: {hasil}")