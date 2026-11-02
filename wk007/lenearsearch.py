values = [14, 7, 22, 9, 7, 31]
Target = 9

index = 0
for num in values:
    if Target == num:
        print(f"Found at index {index}")
        break
    index += 1
else: print("Target not found")