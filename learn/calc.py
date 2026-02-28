a=input("enter the first number: ")
b=input("enter the second number: ")
op=input("enter +,-,/,*,% : ")
a=int(a)
b=int(b)

if op=="+":
    print("sum is ",a+b)
elif op=="-":
    print("sum is ",a-b)
elif op=="*":
    print("sum is ",a*b)
elif op=="/":
    print("sum is ",a/b)
elif op=="%":
    print("sum is ",a%b)
else:
    print("not possible:invalid")