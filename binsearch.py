def binary_search(nums, target) -> tuple[int, int]:
    i = 0
    count = 0
    while i < len(nums):
        count += 1
        if nums[i] == target:
            return i, count
        i += 1
    return -1
    

print(binary_search([1, 3, 3, 3, 5, 8], 3))