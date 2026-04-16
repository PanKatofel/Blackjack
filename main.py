from random import choice
cards = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "Jack": 10,
    "Queen": 10,
    "King": 10,
    "Ace": 1,
}

# Returns random card from the deck
def take():
    return choice(list(cards))

# Returns the sum of card values, including aces
def get_cards_sum(deck: list):
    cards_sum = sum([cards[card] for card in deck])
    aces = deck.count("Ace")

    while cards_sum <= 11 and aces > 0:
        cards_sum += 10
        aces -= 1

    return cards_sum


dealer_cards = [take() for _ in range(2)]
player_cards = [take() for _ in range(2)]

while get_cards_sum(player_cards) < 21:
    print(f"Dealer Cards: {dealer_cards[0]} | ?")
    print(f"Your Cards: " + " | ".join(player_cards))

    action = input("Enter 'take' to take card or anything else to pass: ")

    if action == "take":
        card = take()
        player_cards.append(card)
    else:
        break

player_sum = get_cards_sum(player_cards)

if player_sum > 21:
    print(f"\nDealer Cards: {dealer_cards[0]} | {dealer_cards[1]}")
    print(f"Your Cards: " + " | ".join(player_cards))
    print("You lose")
elif player_sum == 21:
    print(f"\nDealer Cards: {dealer_cards[0]} | {dealer_cards[1]}")
    print(f"Your Cards: " + " | ".join(player_cards))
    print("You win")
else:
    while get_cards_sum(dealer_cards) < 17:
        card = take()
        dealer_cards.append(card)

    print(f"\nDealer Cards: " + " | ".join(dealer_cards))
    print(f"Your Cards: " + " | ".join(player_cards))
    if 21 >= get_cards_sum(dealer_cards) > player_sum:
        print("You lose")
    elif get_cards_sum(dealer_cards) == player_sum:
        print("It's a draw")
    else:
        print("You win")



