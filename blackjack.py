import random
from art import logo

cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]

play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")

while play == 'y':
    print(logo)

    player_cards = []
    computer_cards = []

    player_cards.append(random.choice(cards))
    player_cards.append(random.choice(cards))
    computer_cards.append(random.choice(cards))

    print(f"Your cards: {player_cards}, current score: {sum(player_cards)}")
    print(f"Computer cards: {computer_cards}, current score: {computer_cards[0]}")

    another_card = input("Type 'y' to get another card, 'n' to pass: ")

    if another_card == 'y':
        player_cards.append(random.choice(cards))
        computer_cards.append(random.choice(cards))
        print(f"Your final hand {player_cards}, final score: {sum(player_cards)}")
        print(f"Computer's final hand: {computer_cards}, final score: {sum(computer_cards)}")

    player_total = sum(player_cards)
    computer_total = sum(computer_cards)

    if player_total > 21:
        print("You went over. You lose.")
    elif computer_total > 21 or player_total > computer_total:
        print("You win!")
    elif player_total == computer_total:
        print("Draw!")
    else:
        print("You lose!")

    play = input("Do you want to play another game of Blackjack? Type 'y' or 'n': ")