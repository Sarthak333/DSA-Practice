def count_number(nums, target):
    count = 0
    for num in nums:
        if num == target:
            count += 1
    return count


nums = [3, 2, 3, 1, 3, 2, 3]
print(count_number(nums, 3))  
print(count_number(nums, 2))  