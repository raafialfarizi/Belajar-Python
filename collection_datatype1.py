# listExample = [65, 'Python', 9.37, 89]
# # listExample.insert(1, 'Data Engineer')
# # listExample.append('PHP')
# # print(listExample)
# # listExample.remove('Python')
# # listExample.pop()
# # del listExample[2]
# listExample.clear()
# print(listExample)

# listExample = [40, 59, 20, 77, 80]

# # for item in listExample:
# #   if item % 2 == 0:
# #     print(item)
# if 40 in listExample:
#   print("Terdapat angka 40 didalam listExample")
# else:
#   print("Tidak ada angka tersebut")

# listExample = [40, 59, 20, 77, 80] 
# listExample2 = listExample.copy()
# listExample2[0] = 100
# print(listExample)
# print(listExample2)

listExample = [40, 59, 20, 77, 80] 
listExample2 = [55, 95, 75, 85, 76]
# listExample.sort()
# listExample2.sort()
# print(listExample.index(80))
# print(listExample2.index(85))
# listExample.extend(listExample2)
listExample.reverse()
listExample2.reverse()
print(listExample)
print(listExample2)
# print(listExample+listExample2)

# jadi kalo sort itu urutan yang terkecil ke terbesar, sedangkan reverse itu hanya kebalikan dari variabel yang telah kita buat, (bukan kebalikannya sort)