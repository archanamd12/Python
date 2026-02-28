s1=int(input("enter m1:"))
s2=int(input("enter m2:"))
s3=int(input("enter m3:"))

if (s1+s2+s3)/3>=60 and (s1 >=75 and s2>=75 or s2>=75 and s3>=75 or s3>=75 or s1>=75):
    print("pass")
else :
    print("fail")



    # s1,s2,s3 are passin marks total percent should be above 60 % and atleat 2 subject mark should be above 75
    #take avg