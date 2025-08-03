# class Angka:
#     jumlah = 5

# a = Angka()
# print(a.jumlah)

# class Person:
#     def __init__(self, name, age, score, location):
#       self.name = name
#       self.age = age
#       self.score = score
#       self.location = location
    
#     def greet(self):
#        print("Halo, " + self.name + " dari " + self.location + "!")

# p1 = Person("Asep", 21, 90, "Bogor")
# p2 = Person("Setiawan", 20, 93, "Bekasi")
# p3 = Person("Rahmat", 24, 100, "Tangerang")

# print(p1.__dict__)
# print(p2.__dict__)
# print(p3.__dict__)
# p1.greet()
# p2.greet()
# p3.greet()

class Animal: # Parent class
  def __init__(self, name, age):
    self.name = name
    self.age = age 

  def greet(self):
    print("Hello!")

class Cat(Animal): # child class
  def __init__(self, name, age, color, weight):
    super().__init__(name, age)
    self.color = color
    self.weight = weight 

c1 = Cat("Kitty", 0.7, "White", 1)
c2 = Cat("Oyen", 1, "Orange", 2)
# c1.greet()
# c2.greet()

print(c1.__dict__)
print(c2.__dict__)

class Dog(Animal): # child class
  def __init__(self, name, age, type):
    super().__init__(name, age)
    self.type = type
    