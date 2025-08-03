# tupleExample = ('Python', 37, 6.65, False, 93)
# print(tupleExample)
# tupleExample[1] = 35
# print(tupleExample[0:-1])

# customer = {
#     "nama": "Raafi",
#     "umur": 22
# }
# customer["nama"] = "Joni"
# customer["pekerjaan"] = "Mahasiswa"
# customer.pop("umur")
# print(customer)
# print(customer["nama"])
# print(customer["umur"])

numbers1 = {1, 3, 4, 5, 10}
numbers2 = {3, 4, 10, 7, 8}

intersect = numbers1.intersection(numbers2)
print(intersect)
# untuk print numbers1 dan numbers2 yang tidak ada di keduanya
# sym_difference = numbers1.symmetric_difference(numbers2)
# print(sym_difference)

# gabungan numbers1 dan numbers2 (angka duplikat muncul hanya sekali)
# numbers_union = numbers1.union(numbers2)
# print(numbers_union)

# print numbers 1 yang tidak ada di numbers2
# difference1 = numbers1.difference(numbers2)
# print(difference1)