d = {'a': 1, 'b': 2, 'c': 3}
val = int(input("Enter value: "))

for k, v in d.items():
    if v == val:
        print("Key:", k)
        break


