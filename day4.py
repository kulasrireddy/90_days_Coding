#Remove duplicates from sorted array
nums = list(map(int, input().split()))
i = 0
j = 1
while j < len(nums):
    if nums[i] != nums[j]:
        i += 1
        nums[i] =  nums[j]
    j += 1
print(i+1)

#Remove duplicates from sorted array II
#Given a sorted array, remove duplicates in-place so that each unique number appears at most twice.
nums = list(map(int, input().split()))
if len(nums) <= 2:
    print(len(nums))
else:
    i = 2
    j = 2
    while j < len(nums):
        if nums[j] != nums[i-2]:
            nums[i] = nums[j]
            i += 1
        j += 1
    print(i)


