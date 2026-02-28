n=int(input())

def countDigits(n):
    return len(str(n))


def isarmstrong(n):
    c=countDigits(n)
    t=n
    total=0
    while t>0:
        r=t%10
        total+=r**c
        t//=10
    return total==n
    

if isarmstrong(n):
  print(f"{n} is armstrong")
else:
    print(f"{n} is not armstrong")    