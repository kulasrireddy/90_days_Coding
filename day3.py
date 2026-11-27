#Reverse an array
nums = list(map(int, input().split()))
i = 0
j = len(nums) - 1
while i < j:
    nums[i], nums[j] = nums[j], nums[i]
    i += 1
    j -= 1
print(nums)

#Two Sum II(1-based index)
nums = list(map(int, input().split()))
target = int(input())
i = 0
j = len(nums) - 1
while i < j:
    total = nums[i] + nums[j]
    if total == target:
        print([i+1, j+1])
        break
    elif total < target:
        i += 1
    else:
        j -= 1