
1.name = input("Enter your name: ")
roll_no = input("Enter your roll number: ")
department = input("Enter your department: ")

print("My name is", name + ", my roll number is", roll_no + ", and I belong to the", department, "department.")
2.name=input("enter your name:")
age= int(input("enter your age:"))
print("your age in 10 yrs will be",age+10)

3.name=input("enter your name:")
s= name.upper()
length=len(name)
print(s,length)


4.name=input("enter your name:")
age= int(input("enter your age:"))
print("Your birth year is ",2025-age)



5.name = input("Enter your name: ")
roll_no = input("Enter your roll number: ")
print("Roll No:", roll_no + "| name:", name )


6.first = input("Enter first name: ")
last = input("Enter last name: ")

print(first[0] , last[0] )


7.name = input("Enter your full name: ")
roll = input("Enter your roll number: ")

usernam = name[:3] + roll[-2:]
print("Generated username:", usernam)


8.f = input()
m = input()

if len(f) > len(m):
    print(f)
elif len(m) > len(f):
    print(f)
else:
    print("Equal length")

    
9.name = input("Enter name: ")
roll = input("Enter roll no: ")

m1 = int(input("Enter mark 1: "))
m2 = int(input("Enter mark 2: "))
m3 = int(input("Enter mark 3: "))

total = m1 + m2 + m3
avg = total / 3

print("Total     :", total)
print("Average   :", avg)


10.name = input("Enter name: ")
age = int(input("Enter age: "))

if age < 18:
    print(name, "is a Minor")
elif age < 40:
    print(name, "is an Adult")
else:
    print(name, "is a Senior ")
