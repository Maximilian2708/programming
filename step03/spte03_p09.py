total = int(input("Enter the total: "))
wrap = input("Gift wrap (y/n): ").lower()
if total >= 50:
    if wrap == "y":
        total += 3
        print(f"Total: ${total}")
    else:
        print(f"Total: ${total}")

if total < 50:
    if wrap == "y":
        total += 3
        print(f"Total: ${total}")
    else:
        total += 5
        print(f"Total: ${total}")
    