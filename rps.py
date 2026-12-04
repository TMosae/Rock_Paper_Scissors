import random

# 1. Setup choices and score tracking
choices = ["rock", "paper", "scissors"]
player_score = 0
computer_score = 0

print("Welcome to Rock, Paper, Scissors! First to 2 wins (Best of 3).")

# 2. Loop until either player reaches 2 points
while player_score < 2 and computer_score < 2:
    # Get input and standardize to lowercase/remove extra spaces
    player_choice = input("\nEnter rock, paper, or scissors: ").lower().strip()

    # 3. Handle invalid inputs gracefully
    if player_choice not in choices:
        print("Invalid choice. Please type 'rock', 'paper', or 'scissors'.")
        continue  # Skips the rest of the loop and asks again

    # 4. Computer makes a random choice from the list
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    # 5. Determine the winner using if/elif/else branching
    if player_choice == computer_choice:
        print("It's a tie! No points awarded.")
    elif (
        (player_choice == "rock" and computer_choice == "scissors") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score -> You: {player_score} | Computer: {computer_score}")

# 6. Announce the final match winner
print("\n--- GAME OVER ---")
if player_score == 2:
    print("Congratulations! You won the best-of-three match!")
else:
    print("The computer won the match. Better luck next time!")


