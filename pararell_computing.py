# parallel_sederhana.py
from multiprocessing import Process
import time

def tugas_penjumlahan():
    print("Mulai tugas penjumlahan")
    total = 0
    for i in range(1, 6):
        total += i
        time.sleep(1)   # biar terlihat berjalan
        print("\nPenjumlahan:", total)
    print("Selesai penjumlahan\n")

def tugas_perkalian():
    print("Mulai tugas perkalian")
    total = 1
    for i in range(1, 6):
        total *= i
        time.sleep(1)
        print("Perkalian:", total)
    print("Selesai perkalian\n")

if __name__ == "__main__":
    print("Parallel Computing - Dua Tugas Berjalan Bersamaan")
    p1 = Process(target=tugas_penjumlahan)
    p2 = Process(target=tugas_perkalian)

    #pk start biar proses jln barengan
    p1.start()
    p2.start()

    #join biar main thread nunggu proses selesai
    p1.join()
    p2.join()

    print("Semua tugas selesai")