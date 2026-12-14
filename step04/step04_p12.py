name = input("Enter your name: ")
points = int(input("Enter your points: "))

bar = ""
for count in range(points):
    bar = bar + "*"

print(f"{name}: {bar}")
