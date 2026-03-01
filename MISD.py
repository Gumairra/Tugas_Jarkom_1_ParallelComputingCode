# MISD: Banyak cara untuk satu data
data = 100
print("MISD Computation - Satu Data Banyak Cara")
print(f"Data awal: {data} \nData akan diproses dengan tiga algoritma berbeda")

def algoritma_A(x):
    return x * 2

def algoritma_B(x):
    return x + 100

def algoritma_C(x):
    return x * 2

hasil1 = algoritma_A(data)
hasil2 = algoritma_B(data)
hasil3 = algoritma_C(data)

# Voting mayoritas
if hasil1 == hasil2 or hasil1 == hasil3:
    hasil_akhir = hasil1
elif hasil2 == hasil3:
    hasil_akhir = hasil2
else:
    hasil_akhir = "ERROR"

print("Hasil akhir MISD:", hasil_akhir)