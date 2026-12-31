
name = input("Enter student name: ")
marks = input("Enter student marks: ")

file = open("students.txt", "w")

file.write(name + " - " + marks + "\n")

file.close()

print("Student details saved successfully!")

file = open("students.txt", "r")

print("Saved Student Details:")
print(file.read())

file.close()

