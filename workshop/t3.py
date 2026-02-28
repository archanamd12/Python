n = int(input())
ar = list(map(int, input().split()))

max_value = ar[0]
print(ar[0], end=" ")

for i in ar:
    if i>max_value:
        print(i, end=" ")
        max_value=i
