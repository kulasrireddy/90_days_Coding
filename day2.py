#Second-largest distinct element
nums = list(map(int, input().split()))
largest = float('-inf')
second_largest = float('-inf')
for num in nums:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
if second_largest == float('-inf'):
    print(-1)
else:
    print(second_largest)

#Move zeros to end
nums = list(map(int, input().split()))
i = 0
for j in range(len(nums)):
    if nums[j] != 0:
        nums[i],nums[j] = nums[j], nums[i]
        i += 1
print(nums)