def linear_search(num, target):
    for i in range(len(num)):
        if num[i] == target:
            return i



print(linear_search([3,2,5,1,9,6,4], 4))