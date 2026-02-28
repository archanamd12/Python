attendence=int(input())
income=int(input())
category=input()
cgpa=float(input())

if attendence >=75:
    if attendence>=75 or attendence<=89:
        if income<=200000:
            if category=="SC" or category=='ST':
                print("50000")
            elif category=='OBC':
                print("30000")
            else:
                if cgpa>=8.5 :
                    print("20000")
                else:
                    print("Not eligible")
        else:
            print("Not eligible")   

    
        
else :
    print("Not eligible")    