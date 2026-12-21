print("==================================")
print("          STUDENT GRADE CALCULATOR")
print("==================================")

Take student details
name = input("Enter student name:")

# Take marks in five subjects
m1 = float(input("Enter maths marks:"))
m2 = float(input("Enter python marks:"))
m3 = float(input("Enter physics marks:"))
m4 = float(input("Enter english marks:"))
m5 = float(input("Enter computer marks:"))

# Step 1: Validate marks
if not (0 <= m1 <= 100 and
        0 <= m2 <= 100 and
        0 <= m3 <= 100 and
        0 <= m4 <= 100 and
        0 <= m5 <= 100):

    print("Invalid marks! Enter marks between 0 and 100. ")

else:

    # Calculate total and percentage
    total = m1 + m2 + m3 + m4 + m5
    percentage = total / 5

    # Step 2: Calculate grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    # Step 3: Check pass or fail
    if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40 or m5 < 40:
        result = "FAIL"
    else:
        result = "PASS"

    #  Step 4: Display report card
    print("\n------ REPORT CARD ------") 
    print(f"Student name: {name} ")
    print(f"Total marks : {total:g} / 500 ")
    print(f"Percentage  : {percentage:.1f} ")
    print(f"Grade       : {grade} ")
    print(f"Result      : {result} ")
    print("===========================")
