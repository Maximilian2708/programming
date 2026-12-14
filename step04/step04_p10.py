total = 0
scores = int(input("Enter your scores: "))
for i in range(4):
    scores = int(input("Enter your scores: "))
    total = total + scores

average = total / 5

print(f"Average: {average:.2f}")