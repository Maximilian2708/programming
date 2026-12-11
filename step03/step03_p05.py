# Name: Maximilian Kirsh
# Date: 2026-11-24
# Program:

age = int(input("Please enter your age: "))
permit = input("Do you have a permit? (y/n): ")
permit = permit.lower

if age >= 16 and if permit == "y":
    print("You can drive with an adult!")
else:
    print("Not yet.")
