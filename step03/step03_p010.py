member = input("Club member? (y/n): ").lower()
grade = int(input("Enter your grade (1-12): "))

if member == "y":
    if grade == 12:
        price = 3
    else:
        price = 5
else:
    price = 8

print(f"Price: ${price}")