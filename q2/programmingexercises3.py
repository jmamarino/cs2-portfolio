import time

input("Press Enter to start Programming Activity 3, Exercise 1: Science Club Supply Organizer: ")

supplies = ["Glue", "Scissors", "Paper"]

print()
print("Science Club Supply Organizer")
print()
time.sleep(1)
print("Original Supplies:")
print(supplies)
print()

time.sleep(1)

supplies.append("Tape")

print("Updated List After Adding the Tape:")
print(supplies)
print()

time.sleep(1)

supplies.insert(1, "Markers")

print("Updated List After Inserting the Markers:")
print(supplies)
print()

time.sleep(1)

supplies.remove("Glue")

print("Updated List After After Removing the Glue:")
print(supplies)
print()

time.sleep(1)

print("Total Supplies:", len(supplies))
print()
time.sleep(1)

input("Press Enter to start Programming Activity 3, Exercise 2: Classroom Attendance Counter: ")

attendance = [
    "Present", "Absent", "Present",
    "Present", "Absent", "Present"
]

print()
print("Classroom Attendance Counter")
print()

time.sleep(1)

for i in range(len(attendance)):
  print("Student", i + 1, ":", attendance[i])
  time.sleep(1)

print()

time.sleep(1)

print("Attendance Summary")
print()

time.sleep(1)

print("Total Students:", len(attendance))
time.sleep(1)
print("Present:", attendance.count("Present"))
time.sleep(1)
print("Absent:", attendance.count("Absent"))

