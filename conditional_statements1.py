x = 6
y = 8
z = 17

print(x < y)
print(x > y)
print(not(x > y))
print(x < y and y > z)
# x < y = 6 < 8 = True (Statement 1)
# y > z = 8 > 17 = False (statement 2)
# Statement 1 and Statement 2 = True and False = False
# namun jika menggunakan "or" maka hasilnya(output) akan True. Contoh:
print(x < y or y > z)

# Jadi jika menggunakan "or" walaupun yang benar salah satu saja seperti contoh diatas, maka hasilnya tetap True, sedangkan "and" keduanya harus benar, baru dikatakan True