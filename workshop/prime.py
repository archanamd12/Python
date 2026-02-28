n=int(input())
flag=0
for i in range (2,n):
    if n%i==0:
        flag=1
   
if flag==1:
    print(" not prime")
else:
    print("prime")


#another way
#   count=0;
#  for i in range(1,n+1):   
# if n%i==0:
# count+=1
# if count==2:
# print("is prime number")
# else print("not prime number")    