n=int(input("enter a number: "))
a=n
r=0
while a>0:
    d=a%10
    r=r*10 +d
    a=a//10
if r==n:
    print("palindrome")    
else:
    print("not palindrome")    