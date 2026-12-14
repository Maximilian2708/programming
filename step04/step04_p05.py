PASSWORD = "python123"

password = input("Enter the password: ")

while password != PASSWORD:
    print("Try again!")
    password = input("Enter the password: ")

print("Access granted!")