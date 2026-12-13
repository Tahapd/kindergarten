import random

choices = ["rock", "paper", "scissors"]

def get_player_choice():
    while True:
        player_choice = input("Please type rock/paper/scissors => ")
        player_choice = player_choice.lower().strip()

        if player_choice in choices:
            return player_choice

        print("Try Again ...")


def get_computer_choice():
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    winning_combinations = {
        ("rock", "scissors"),
        ("paper", "rock"),
        ("scissors", "paper")
    }

    if player_choice == computer_choice:
        return "Draw!"

    if (player_choice, computer_choice) in winning_combinations:
        return "Player Wins!"

    return "Computer Wins!"

################ Main game execution starts here :) ################
computer_choice = get_computer_choice();player_choice = get_player_choice()
print(f"{player_choice} VS {computer_choice}")
print(determine_winner(player_choice, computer_choice))
###################################################################