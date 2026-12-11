LATE = .25

days = int(input("How many days late? "))
fee = days * LATE
if fee > 5:
    fee = 5
print(f"Fee: ${fee}")
