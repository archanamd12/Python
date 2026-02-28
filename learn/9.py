x=input("enter the number:")
i=0
j=len(x)-1
while(i<=j):
    if x[i]==x[j]:
       flag=1
i=i+1
j=j-1

if flag==1 :
    print("palindrome")