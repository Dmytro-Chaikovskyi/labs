print("Hello, World!")

name = "Дмитро"          # str
age = 17                 # int
height = 1.80            # float
is_student = True        # bool
nothing = None           # NoneType
numbers = [1, 2, 3]      # list
person = {"name": "Дмитро", "group": "11-кі"}  # dict
coordinates = (10, 20)   # tuple
unique = {1, 2, 3}       # set

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))
print(nothing, type(nothing))
print(numbers, type(numbers))
print(person, type(person))
print(coordinates, type(coordinates))
print(unique, type(unique))

a = 10
b = 3

# Арифметичні оператори
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# Оператор присвоєння
a += 2
print(a)

# Оператори порівняння
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
print(a == b)
print(a != b)

# Логічні оператори
print(a > 5 and b > 1)
print(a > 20 or b > 1)
print(not a > 20)

# Оператори належності та тотожності
print(2 in numbers)
print(nothing is None)