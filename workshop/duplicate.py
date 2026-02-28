nums=input().split()
i=0
while i <len(nums)-1:
    j=i+1
    while j<len(nums):
        if nums[j]==nums[i]:
            nums.pop(j)
        else:
            j=j+1
    i=i+1 


print(nums)