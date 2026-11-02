# Age = int(input("Check eligibility to vate: "))

# if Age >= 18:
#     print("Eligible")
# else:
#     print("Not eligible")

# Selling_price = int(input("Enter selling price: "))
# Cost_price = int(input("Enter cost price: "))

# Profit = Selling_price - Cost_price
# if Profit >= 0:
#     print("You made a profit.")
# else:
#     print("You made a loss.")

year = int(input("What year where you born: "))
currentyr = int(input("What is the current year: "))

age = currentyr - year

#print(Age)

if age <= 12:
    print("You are child ma nigga")
elif age >= 13 and age <= 19:
    print("You are genZ")
elif age >= 20:
    print("You are an elder sir.")
