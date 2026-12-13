a = 10
b = 10
print(id(a))
print(id(b))  # smae integer objects are stored in the same memory location

a = [10]
b = [10]
print(id(a))
print(id(b))  # different list obbjects are stored in different memory locations