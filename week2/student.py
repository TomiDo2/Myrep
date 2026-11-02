students = [["Samuel", 80, 75, 90], ["David", 55, 60, 50], ["Mary", 35, 40, 30], ["John", 65, 70, 68]]

for student in students:
    Name = student[0]
    #print(name)
    total = 0
    for score in student[1:]:
        total += score
    
    average = total/3
    #print(average)


    if average >= 70 or average <= 100:
        Grade = "A"
    elif  average >= 60 or average <= 69:
        Grade = "B"
    elif average >= 50 or average <= 59:
        Grade = "C"
    elif average >= 45 or average <= 49:
        Grade = "D"
    elif average >= 40 or average <= 44:
        Grade = "E"
    elif average >= 0 or average <= 39:
        Grade = "F"
    print(f"{Name} Average: {round(average, 2)} Grade: {Grade}")
