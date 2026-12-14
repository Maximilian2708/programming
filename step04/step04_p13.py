count = 0
total = 0

number = int(input("Enter a number (0 to stop): "))
while number != 0:
    count = count + 1
    total = total + number
    number = int(input("Enter a number (0 to stop): "))

print(f"You entered {count} numbers.")
print(f"The total is {total}")