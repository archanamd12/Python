n=int(input("enter the amount to withdraw:"))
r=n
if r>=500:
        print("500 * ",n//500)
        r=r%500
if r>=200:
        print("200 *",r//200)
        r=r%200
        
if r<200 :
        print("100 * ",r//100)
        r=r%100