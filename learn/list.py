m=[33,35,67,"math"]
for i in m:
  print(i)

#m.append(99)  #insert at the end
m.insert(1,99)   #insert at position 1
print(m)

print('math' in m)
print(len(m))

i=0
while i< len(m):
    print(m[i])
    i+=1

m.clear()  
m.pop() #remove the last element
m.pop(1)# remove the elemnt at index 1
print(m) 
