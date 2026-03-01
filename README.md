# Tugas Parallel Computing
## Implementasi Flynn’s Taxonomy (SISD, SIMD, MISD, MIMD)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Course](https://img.shields.io/badge/Course-Parallel%20Computing-blueviolet)
![Architecture](https://img.shields.io/badge/Flynn-Taxonomy-red)
![Parallelism](https://img.shields.io/badge/Model-SISD%20%7C%20SIMD%20%7C%20MISD%20%7C%20MIMD-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

### 👤 Nama
Nama: Gumairra  
Mata Kuliah: Komputasi Paralel  

---

## 📌 Deskripsi Tugas

Project ini merupakan implementasi konsep arsitektur komputasi paralel berdasarkan Flynn’s Taxonomy, yaitu:

1. SISD (Single Instruction, Single Data)
2. SIMD (Single Instruction, Multiple Data)
3. MISD (Multiple Instruction, Single Data)
4. MIMD (Multiple Instruction, Multiple Data)

Setiap tipe diimplementasikan menggunakan bahasa Python untuk menunjukkan perbedaan cara kerja dan eksekusinya.

---

## 🟢 1. SISD (Single Instruction, Single Data)
Satu instruksi dijalankan pada satu data secara berurutan (serial).

Contoh pada program:
- Penjumlahan angka 1 sampai n
- Dieksekusi satu per satu menggunakan satu alur kontrol

Karakteristik:
- Tidak paralel
- Menggunakan satu core
- Eksekusi sequential

---

## 🔵 2. SIMD (Single Instruction, Multiple Data)
Menjalankan satu instruksi yang sama pada banyak data sekaligus.

Contoh pada program:
- Operasi aritmatika pada seluruh elemen list
- Instruksi yang sama diterapkan ke semua data

Karakteristik:
- Data-level parallelism
- Cocok untuk pemrosesan array atau matriks

---

## 🟣 3. MISD (Multiple Instruction, Single Data)
Menjalankan beberapa instruksi berbeda pada data yang sama.

Contoh pada program:
- Beberapa fungsi berbeda dijalankan terhadap input yang sama

Karakteristik:
- Jarang digunakan
- Biasanya untuk fault tolerance
- Banyak algoritma, satu input

---

## 🔴 4. MIMD (Multiple Instruction, Multiple Data)
Beberapa processor menjalankan instruksi berbeda pada data berbeda secara paralel.

Contoh pada program:
- Menggunakan multiprocessing
- Beberapa proses berjalan bersamaan

Karakteristik:
- Paralel
- Asynchronous
- Digunakan pada multicore CPU dan sistem terdistribusi

---

## ⚙ jalankan Program

```bash
py sisd.py   # untuk melihat proses serial
py simd.py   # untuk melihat konsep SIMD
py misd.py   # untuk melihat konsep MISD
py mimd.py   # untuk melihat proses paralel
```
Terima Kasih !