nums = [1,2,3,2,4,2,5]
val = 2

nums = [x for x in nums if x != val]

print("Updated list:", nums)
print("Length:", len(nums))