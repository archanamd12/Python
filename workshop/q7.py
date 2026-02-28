nums=[int(v) for v in input().split()]
#s=input()
#a=s.split()
#nums=[int(v) for v in a]


# rotate left
#x=nums.pop(0)
#nums.append(x)



# rotate ryt
x=nums.pop()
nums.insert(0,x)
print(nums)

