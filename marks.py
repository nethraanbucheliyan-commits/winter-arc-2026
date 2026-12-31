
name = input("Enter student name: ")
marks = input("Enter student marks: ")

file = open("students.txt", "a")

file.write(name + " - " + marks + "\n")

file.close()

print("Student details saved successfully!")

file = open("students.txt", "r")

print(file.read())

file.close()
