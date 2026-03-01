from multiprocessing import Process

A = 8
B = 12

def penjumlahan():
    total = 0
    for i in range(1, A-2):
        total += A + B
        print("Penjumlahan:", total)

def perkalian():
    total_2 = 0
    for j in range(1, 5):
        total_2 += A * B
        print("Perkalian:", total_2)

if __name__ == "__main__":
    p1 = Process(target=penjumlahan)
    p2 = Process(target=perkalian)

    p1.start()
    p2.start()

    p1.join()
    p2.join()