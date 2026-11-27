#Largest element in Array
nums = list(map(int, input().split()))
largest = 0
for num in nums:
    if num > largest:
        largest = num
print(num)

#Linear search
nums = list(map(int, input().split()))
target = int(input())
for i in range(len(nums)):
    if nums[i] == target:
        print(i)
        break
else:
    print(-1)