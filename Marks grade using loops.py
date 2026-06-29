# Student Marks Analyzer

n = int(input("Enter number of students: "))

total = 0
pass_count = 0
fail_count = 0

highest = None
lowest = None

for i in range(1, n + 1):
    marks = int(input(f"Enter marks of Student {i}: "))

    # Validation
    if marks < 0 or marks > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        continue

    total += marks

    # Highest and Lowest
    if highest is None or marks > highest:
        highest = marks

    if lowest is None or marks < lowest:
        lowest = marks

    # Pass / Fail
    if marks >= 35:
        pass_count += 1
    else:
        fail_count += 1

average = total / (pass_count + fail_count)

print("\n------ Student Report ------")
print("Total Marks      :", total)
print("Average Marks    :", round(average, 2))
print("Highest Marks    :", highest)
print("Lowest Marks     :", lowest)
print("Students Passed  :", pass_count)
print("Students Failed  :", fail_count)