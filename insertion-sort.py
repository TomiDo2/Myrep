def insertion_sort(nums):
    #n = nums[0]
    #print(n)
    comp = 0
    if len(nums) == 0:
        return []

    
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            comp += 1
            #print(nums[i], nums[j])
            if nums[i] > nums[j] and nums[i-1] < nums[j]:
                comp += 1
                #print(nums[i], nums[j])
                nums[i], nums[j] = nums[j], nums[i]
    if nums[len(nums)-2] > nums[len(nums)-1]:
        #comp += 1
        nums.insert(0, nums[j])
        nums.pop(len(nums)-1)

    return nums, comp




nums = [5, 2, 4, 1]
print(insertion_sort(nums))

