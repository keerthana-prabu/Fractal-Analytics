#Exercise 5 – Student Marks Analysis
#Concepts: Lists, built-in functions and basic data literacy.

marks = [85,75,38,90,65]

total  = sum(marks)
average = total/len(marks)

highest = max(marks)
lowest = min(marks)

passed = 0

for mark in marks:
    if mark >=40:
        passed += 1

print("Student Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Number of Students Passed:", passed)