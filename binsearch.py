# def binary_search(nums, target) -> tuple[int, int]:
#     i = 0
#     count = 0
#     while i < len(nums):
#         count += 1
#         if nums[i] == target:
#             return i, count
#         i += 1
#     return -1



# def binary_search(nums, target) -> tuple[int, int]:
#     mid = len(nums)// 2
#     start = 0
#     end = len(nums) - 1

#     i = 0
#     comp = 0
#     while i <= end:
#         comp += 1
#         if target in range(nums[mid], nums[end]):
#             return target, comp
#         if target in range(nums[start], nums[mid]):
#             return target, comp
#         i+= 1
#     return -1, comp

# print(binary_search([1, 3, 3, 3, 5, 8], 3))





# def binary_search(nums, target) -> tuple[int, int]:
#     mid = len(nums)// 2
#     start = 0
#     end = len(nums) - 1

#     i = 0
#     comp = 0
#     while i <= end:
#         comp += 1
#         if nums[i] in range(nums[mid+1], nums[end]) and nums[i] == target:
#             return i, comp
#         if nums[i] in range(nums[start], nums[mid]) and nums[i] == target:
#             return i, comp
#         i+= 1
#     return -1, comp

# print(binary_search([1, 3, 3, 3, 5, 8], 3))




# def binary_search(nums, target) -> tuple[int, int]:
#     start = 0
#     end = len(nums)-1
#     comp = 0
#     y = -1

    
#     while start <= end:
#         comp += 1
#         mid = (start + end)//2
#         if nums[mid] == target:
#             y = mid
#             end = mid - 1
#         elif target < nums[mid]:
#             end = mid - 1
#         else:
#             start = mid + 1
#     return y, comp

# print(binary_search([1, 3, 3, 3, 5, 8,9,10], 8))


# def binary_search(nums, target) -> tuple[int, int]:
#     start = 0
#     end = len(nums) - 1
#     mid =  (start + end)//2
#     #nnums = []

#     if nums[mid] == target:
#         return mid
#     if  target < nums[mid]:
#         end = mid -1
#         #nums[: mid]
#     else:
#         start = mid + 1
#         #nums[mid: ]

# print(binary_search([1, 2, 3, 4, 5, 8], 8))



# #My code

# def binary_search(nums, target) -> tuple[int, int]:
#     #start = 0
#     #end = len(nums) - 1
#     mid =  len(nums)//2
#     nnums = []

#     if nums[mid] == target:
#         return mid
#     if  target < nums[mid]:
#         nnums.extend(nums[: mid])
#         nums = nnums
#     else:
#         nnums.extend(nums[mid: ])
#         nums = nnums
#     return binary_search(nums, target)

# print(binary_search([1, 2, 3, 4, 5, 8], 8))


def binary_search(nums, target, offset = 0) -> int:
    
    if len(nums) == 0:
        return -1

    mid =  len(nums)//2
    nnums = []

    if nums[mid] == target:
        return offset + mid
    
    if  target < nums[mid]:
        nnums.extend(nums[:mid])
        nums = nnums
    else:
        nnums.extend(nums[mid+1: ])
        offset += mid+1
        nums = nnums
    return binary_search(nums, target, offset)

print(binary_search([1, 2, 3, 4, 5, 8], 5))




# #working AI

# def binary_search(nums, target):

#     def search(low, high, comparisons, result):

#         if low > high:
#             return result, comparisons

#         mid = (low + high) // 2
#         comparisons += 1

#         if nums[mid] == target:
#             result = mid
#             return search(low, mid - 1, comparisons, result)

#         elif nums[mid] > target:
#             return search(low, mid - 1, comparisons, result)

#         else:
#             return search(mid + 1, high, comparisons, result)

#     return search(0, len(nums) - 1, 0, -1)

# print(binary_search([1, 3, 3, 3, 4, 5], 3))





# #with the help of ai fix no left most in case of replica

# def binary_search(nums, target, start=None, end=None, comp = 0) -> int:
#     if start is None:
#         start = 0
#     if end is None:
#         end = len(nums)-1

#     if start > end:
#         return -1, comp
    
#     comp += 1
#     mid =  (start + end)//2

#     if nums[mid] == target:
#         return mid, comp
#     elif target < nums[mid]:
#         end = mid - 1
#     elif target > nums[mid]:
#         start = mid + 1
#     return binary_search(nums, target, start, end, comp)

# print(binary_search([1, 3, 3, 3, 5, 8], 8))