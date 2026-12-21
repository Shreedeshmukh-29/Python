a = [2,3,4,5,6]

print(type(a))
print("lenght 0f list:",len(a))
print(a)
a[0] = 1
a[1] = 2
print("before chanege:",a)
a.append(10)
print("before append:",a)
print("lenght 0f list:",len(a)) # it showes list is mutable