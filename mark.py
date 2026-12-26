name = input("Enter your name: ")
marks = []

for i in range(1, 6):
    marks.append(float(input("Enter marks: ")))
total = sum(marks)
average = total / 5

if average >= 90:
    grade = "O"
elif average >= 75:
    grade = "A"
elif average >= 50:
    grade = "B"
else:
    grade = "Fail"
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", average)
print("Grade:", grade)
# Student Marks Calculator

## Description
A Python program to calculate student marks.

## Features
- Enter student name
- Enter five subject marks
- Calculate total marks
- Calculate average
- Display grade

## Technology
Python

## AI Assistance
Created with AI guidance and modified by me.