# for i in range(100):
#     print("Looping!")

# for i in range(0, 9, 1):
#     print(i)

# MENGGUNAKAN BREAK
# angka kelipatan 3, tapi stop di 21

# for i in range(3, 50, 3):
#     if i == 21:
#         break
#     print(i)

# MENGGUNAKAN CONTINUE
# Print angka ganjil dari 1 sampai 10
# for i in range(1, 11):
#     # jika tidak habis dibagi 2
#     if i % 2 == 0:
#      continue   
#     print(i)

# cara lain (yang sama)
# for i in range(1, 11):
#     # jika tidak habis dibagi 2
#     if i % 2 != 0:  
#      print(i)


# While statement
uang = 1000000
while(uang > 0):
    print("Masih punya uang: "+  str(uang))
    uang -= 50000 # uang = uang - 50000

print("Uang sudah habis!, Silahkan bekerja kembali untuk mendapatkan uang:)")
