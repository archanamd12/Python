import math
a=int(input())
b=int(input())
x=math.ceil(a/5)*5
y=math.floor(b/5)*5
n=(y-x+5)//5 +1
print(n)