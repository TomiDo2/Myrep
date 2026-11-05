def recursive_bin_search(nums, target, left = 0, right = None, index = -1, comparison = 0 ):
    if right == None:
        right = len(nums) - 1
    #Base case
    if left > right:
        return index, comparison

    #recursive case
    comparison += 1
    mid = (left + right)  // 2
    if target > nums[mid]:
        return recursive_bin_search(nums, target, mid + 1, right, index, comparison)
    elif target < nums[mid]:
        return recursive_bin_search(nums, target, left, mid - 1, index, comparison)
    else:
        index = mid
        return recursive_bin_search(nums, target, left, mid - 1, index, comparison)

    
        


print(recursive_bin_search([1, 3, 3, 3, 5, 8], 3))

