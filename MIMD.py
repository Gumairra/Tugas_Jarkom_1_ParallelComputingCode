# Input: D #same input data

#Run multiple programs
# result1 ← AlgorithmA(D)
# result2 ← AlgorithmB(D)
# result3 ← AlgorithmC(D)

#Majority voting
# if result1 == result2 or result1 == result3 then
#     final_result ← result1
# elif result2 == result3 then
#     final_result ← result2
# else
#     final_result ← ERROR #no consensus
# end if

# Output: final_result


A = 8
B = 12
total = 0
total_2 = 0
print("Ini MIMD Computation - Banyak Perintah Banyak Data")

for i in range (1, A-2):
    total += A + B
    print(f"\nPenjumlahan A dan B step {i}: \nTotal = {total}") 

for j in range (1, 5):
    total_2 += A*B 
    print(f"Perkalian A dan B step ke {j}: \nTotal = {total_2}")

print("\nFinal MIMD sum is", total)
print("Final MIMD multiplication is", total_2)