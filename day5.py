# # #Pair Sum Exists
# # #Given a sorted array and a target, determine whether two elements add up to the target.
nums = list(map(int, input().split()))
target = int(input())
i = 0
j = len(nums) - 1
while i < j:
    total = nums[i] + nums[j]
    if total == target:
        print(True)        
        break
    elif total < target:
        i += 1
    else:
        j -= 1
else:
    print(False)

# #Two Sum II
# nums = list(map(int, input().split()))
target = int(input())
i = 0
j = len(nums) - 1
while i < j:
    total = nums[i] + nums[j]
    if total == target:
        print([i+1,j+1])
        break
    elif total < target:
        i += 1
    else:
        j -= 1
else:
    print(-1,-1)

#3SUM
nums = list(map(int, input().split()))
res = []
nums.sort()
for i in range(len(nums)):
    if i > 0 and nums[i] == nums[i-1]:  #duplicates skiping
        continue
    k = nums[i]
    left = i + 1
    right = len(nums) - 1
    while left < right:
        total = k + nums[left] + nums[right]
        if total == 0:
            res.append([k, nums[left],nums[right]])
            left += 1
            right -= 1
            while left < right and nums[left] == nums[left-1]:  #duplicates skipping from left side
                left += 1
            while left < right and nums[right] == nums[right+1]:  #duplicates skipping from right side
                right += 1
        elif total < 0:
            left += 1
        else:
            right -= 1
print(res)
        