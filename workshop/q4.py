n=int(input("enter the amount: "))
amount= n-100  
if amount>=500:
    print("500 * ",amount//500)
    amount=amount%500


if amount<500:
    
    if amount>=200:
        print("200 *",amount//200)
        amount=amount%200
        
if amount<200 :
        print("100 * ",amount//100+1)
        amount=amount%100
       
#can be done without if 
#amount-=100
#n_500=amount//500
#amount%=500