numbers = [12, 5, 27, 8, 14]
smallest = numbers[0]
largest = numbers[0]
Total = 0
for num in numbers:
    if num < smallest:
        smallest = num
    if num > largest:
        largest = num
    Total += num
Average = Total/len(numbers)
#print(smallest)
#print(largest)
print(Total)
print(Average)