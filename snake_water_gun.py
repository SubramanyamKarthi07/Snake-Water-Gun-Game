import random

# List of available choices
choices = ["snake", "water", "gun"]

# Computer randomly selects one choice from the list
computer = random.choice(choices)

# Take input from the user and convert it to lowercase
you = input("Enter your choice (Snake, Water, Gun): ").lower()

# Check if the user entered a valid choice
if you not in choices:
    print("❌ Invalid choice!")
    print("Please enter only: Snake, Water, or Gun.")

# If both the user and computer choose the same option, it's a draw
elif you == computer:
    print(f"\nYou chose      : {you.capitalize()}")
    print(f"Computer chose : {computer.capitalize()}")
    print("\n🤝 It's a Draw!")

# Check all winning combinations for the user
elif (you, computer) in [
    ("snake", "water"),   # Snake drinks Water
    ("water", "gun"),     # Water damages Gun
    ("gun", "snake")      # Gun kills Snake
]:
    print(f"\nYou chose      : {you.capitalize()}")
    print(f"Computer chose : {computer.capitalize()}")
    print("\n🎉 Congratulations! You Win!")

# If none of the above conditions are true, the computer wins
else:
    print(f"\nYou chose      : {you.capitalize()}")
    print(f"Computer chose : {computer.capitalize()}")
    print("\n😔 You Lose! Better luck next time.")