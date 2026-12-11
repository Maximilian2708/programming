# Name: Maximilian Kirsh
# Date: 2026-11-24
# Program:

number = int(input("Please enter a number: "))

if number < 0:
    description = "Negative"
elif number == 0:
    description = "Zero"
elif number > 0:
    description = "Positive"
else:
    description = "Null"

print(f"Your number is {description}")
    
