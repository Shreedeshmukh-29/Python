a = bytearray ([97, 66, 67])
print(a)    # bytearray (b'aBC')
a[0] = 65   # bytearray can be modified (mutable)
print(a)    # bytearray (b'ABC')