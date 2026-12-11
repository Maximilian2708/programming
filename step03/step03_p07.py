SECRET = "python"

guess = input("Enter the secret word: ").lower()

if guess == SECRET:
    print("Congratulations! You've guessed the secret word!")
else:
    print("Sorry, that's not the secret word.")