"""
Rock, Paper, Scissors
----------------------
A simple console game against the computer, with score tracking
across multiple rounds and a "play again" prompt.
"""

import random

CHOICES = ["rock", "paper", "scissors"]

BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

EMOJI = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️",
}


def get_user_choice():
    """Prompt the user until they enter a valid choice (or an abbreviation)."""
    shortcuts = {"r": "rock", "p": "paper", "s": "scissors"}

    while True:
        raw = input("\nChoose (r)ock, (p)aper, or (s)cissors: ").strip().lower()

        if raw in CHOICES:
            return raw
        if raw in shortcuts:
            return shortcuts[raw]

        print("Sorry, I didn't catch that. Please type rock, paper, or scissors.")


def get_computer_choice():
    return random.choice(CHOICES)


def decide_winner(user, computer):
    """Return 'user', 'computer', or 'tie'."""
    if user == computer:
        return "tie"
    if BEATS[user] == computer:
        return "user"
    return "computer"


def print_round_result(user, computer, winner):
    print(f"\nYou chose:      {EMOJI[user]}  {user.title()}")
    print(f"Computer chose: {EMOJI[computer]}  {computer.title()}")

    if winner == "tie":
        print(f"It's a tie — you both picked {user}.")
    elif winner == "user":
        print(f"{user.title()} beats {computer} — you win this round!")
    else:
        print(f"{computer.title()} beats {user} — computer wins this round.")


def ask_play_again():
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


def main():
    user_score = 0
    computer_score = 0
    ties = 0
    round_number = 1

    print("=" * 40)
    print("   ROCK · PAPER · SCISSORS")
    print("=" * 40)
    print("Rock beats scissors, scissors beat paper, paper beats rock.")

    while True:
        print(f"\n--- Round {round_number} ---")

        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        winner = decide_winner(user_choice, computer_choice)

        print_round_result(user_choice, computer_choice, winner)

        if winner == "user":
            user_score += 1
        elif winner == "computer":
            computer_score += 1
        else:
            ties += 1

        print(f"\nScore — You: {user_score}  |  Computer: {computer_score}  |  Ties: {ties}")

        if not ask_play_again():
            break

        round_number += 1

    print("\n" + "=" * 40)
    print("Final Score")
    print(f"You: {user_score}  |  Computer: {computer_score}  |  Ties: {ties}")

    if user_score > computer_score:
        print("🎉 You win the match overall!")
    elif computer_score > user_score:
        print("💻 The computer wins the match overall.")
    else:
        print("🤝 The match ends in an overall tie.")

    print("Thanks for playing!")


if __name__ == "__main__":
    main()