import random

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        return "user"
    else:
        return "computer"

def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]

    print("Welcome to Rock Paper Scissors!")
    print("Choose: rock, paper, or scissors")

    while True:
        user_choice = input("Your choice: ").lower().strip()
        if user_choice not in choices:
            print("Invalid choice. Please choose rock, paper, or scissors.")
            continue

        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)
        if winner == "tie":
            print("It's a tie!")
        elif winner == "user":
            print("You win!")
        else:
            print("Computer wins!")

        play_again = input("Play again? (y/n): ").lower().strip()
        if play_again != 'y':
            break

if __name__ == "__main__":
    rock_paper_scissors()
