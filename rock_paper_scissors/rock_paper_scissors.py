import random

user_name = input("Enter your name: ")
print(f"Hello, {user_name}")

score = 0
try:
    with open("rating.txt", "r", encoding="utf-8") as file:
        for line in file:
            name, saved_score = line.strip().split()
            if name == user_name:
                score = int(saved_score)
                break
except FileNotFoundError:
    pass

raw_options = input()
if raw_options == "":
    options = ["rock", "paper", "scissors"]
else:
    options = raw_options.split(",")

print("Okay, let's start")

while True:
    user_choice = input()
    if user_choice == "!exit":
        print("Bye!")
        break
    if user_choice == "!rating":
        print(f"Your rating: {score}")
        continue
    if user_choice not in options:
        print("Invalid input")
        continue

    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        print(f"There is a draw ({computer_choice})")
        score += 50
    else:
        idx = options.index(user_choice)
        reordered = options[idx + 1:] + options[:idx]
        half = len(reordered) // 2
        stronger_options = reordered[:half]

        if computer_choice in stronger_options:
            print(f"Sorry, but the computer chose {computer_choice}")
        else:
            print(f"Well done. The computer chose {computer_choice} and failed")
            score += 100