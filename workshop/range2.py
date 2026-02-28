a=[27,53,12,32,19]

#for v in range(0,len(a),2):
  #  if v+1<len(a):
   #  print(a[v],a[v+1])
   # else:
    #   print(a[v]) 
   
    
for i,v in enumerate(a):  # use inumerate instead of range
    print (v,"is at ", i)

