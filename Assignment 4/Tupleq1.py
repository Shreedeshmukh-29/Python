a = (10,20,30,40,50)

print(type(a))
print("lenght 0f Tuple:",len(a))
print(a)
a[0] = 11 # error showes not modifyed element(immutable)
print(a)
a.append(60) # error showes not added new element(immutable)
print(a)