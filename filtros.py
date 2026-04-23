list = {1, 2,3, 4, 5}
nuevo = list(filter(lambda x: x % 2 == 0, list))
print(nuevo)
