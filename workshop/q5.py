t_24=int(input())
h=t_24//100
m=t_24%100

if h<12:
     c="am"
else :
     c="pm" 

if h==0:
        h=12
elif h<12:
        h=h 
elif h >12:
        h=h-12
if m<60:
    print(f"{h} {m}{c}")
else :
    print("invalid")
