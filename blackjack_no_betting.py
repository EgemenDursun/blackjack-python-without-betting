import random

# Initialize a 2-deck shoe (8 of each card rank)
deck = ["A", "A", "A", "A", "A", "A", "A", "A",
        2, 2, 2, 2, 2, 2, 2, 2,
        3, 3, 3, 3, 3, 3, 3, 3,
        4, 4, 4, 4, 4, 4, 4, 4,
        5, 5, 5, 5, 5, 5, 5, 5,
        6, 6, 6, 6, 6, 6, 6, 6,
        7, 7, 7, 7, 7, 7, 7, 7,
        8, 8, 8, 8, 8, 8, 8, 8,
        9, 9, 9, 9, 9, 9, 9, 9,
        10, 10, 10, 10, 10, 10, 10, 10,
        "Q", "Q", "Q", "Q", "Q", "Q", "Q", "Q",
        "K", "K", "K", "K", "K", "K", "K", "K",
        "J", "J", "J", "J", "J", "J", "J", "J"]

random.shuffle(deck)

def getcard_value(card):
    """Returns the numerical value of a single card."""
    if card in ["J", "K", "Q", 10]:
        return 10
    elif card == "A":
        return 11
    else:
        return card

def hand_value(hand):
    """
    Calculates the total value of a hand.
    Dynamically adjusts Ace values from 11 to 1 if the total exceeds 21.
    """
    total = sum(getcard_value(card) for card in hand)
    ace_total = hand.count("A")

    while total > 21 and ace_total > 0:
        total -= 10
        ace_total -= 1

    return total

def is_blackjack(hand):
    """Checks if a 2-card hand is a natural Blackjack (21)."""
    if len(hand) == 2 and hand_value(hand) == 21:
        return True
    else:
        return False

print("Game Starts")

# Initialize empty hands
p1 = []
p2 = []
house = []

# Deal two cards to each player and the house in alternating order
for hand in (p1,p2,house):
    hand.append(deck.pop())
for hand in (p1,p2,house):
    hand.append(deck.pop())

# Track whether a player is excluded from further play (e.g., due to initial Blackjack)
determination = {"p1": False, "p2": False}

# Initial Blackjack checks
house_bj = is_blackjack(house)
p1_bj = is_blackjack(p1)
p2_bj = is_blackjack(p2)

# Resolve hands immediately if the House has Blackjack
if house_bj:
    print("House has BlackJack!")
    if p1_bj:
        print("Player 1 pushes (Also has BlackJack)")
    else:
        print("Player 1 loses")

    if p2_bj:
        print("Player 2 pushes (Also has BlackJack)")
    else:
        print("Player 2 loses")

    determination["p1"] = True
    determination["p2"] = True
else:
    # If house doesn't have Blackjack, check if players do
    if p1_bj:
        print("Player 1 has BlackJack! Player 1 wins")
        determination["p1"] = True
    if p2_bj:
            print("Player 2 has BlackJack! Player 2 wins")
            determination["p2"] = True

# Reveal the house's first card (upcard) so players can make strategic decisions
if not house_bj:
    print(f"\nHouse is showing: {house[0]} and [?]")
    print("-" * 30)

# Player 1's Turn (only runs if they didn't get an initial Blackjack or lose to the house)
if not determination["p1"]:
    while True:
        total = hand_value(p1)
        print(f"Player 1 has {p1}")
        print(f"Total is: {total} ")
        choice = input("Player 1, hit or stay? :").lower()

        if choice == "hit":
            new_card = deck.pop()
            p1.append(new_card)
            total = hand_value(p1)
            print(f"Player 1 drew {new_card}")
            print(f"Total is now: {total}")
            if total > 21:
                print("Player 1 busted - loses.")
                break
            elif total == 21:
                print("Player 1 reached 21!")
                break

        elif choice == "stay":
            print(f"Player 1 stays at {total}")
            break

# Player 2's Turn
if not determination["p2"]:
    while True:
        total = hand_value(p2)
        print(f"Player 2 has {p2}")
        print(f"Total is: {total} ")
        choice = input("Player 2, hit or stay? :").lower()

        if choice == "hit":
            new_card = deck.pop()
            p2.append(new_card)
            total = hand_value(p2)
            print(f"Player 2 drew {new_card}")
            print(f"Total is now: {total}")
            if total > 21:
                print("Player 2 busted - loses.")
                break
            elif total == 21:
                print("Player 2 reached 21!")
                break

        elif choice == "stay":
            print(f"Player 2 stays at {total}")
            break

# Check if any players survived their turn without busting
p1_remains = (not determination["p1"]) and hand_value(p1) <= 21
p2_remains = (not determination["p2"]) and hand_value(p2) <= 21

# House Turn and Final Scoring
if p1_remains or p2_remains:
    # House hits on 16 or below
    while hand_value(house) <= 16:
        new_card = deck.pop()
        house.append(new_card)
        print(f"House drew a {new_card}")
        print(f"Total is now: {hand_value(house)}")

    house_total = hand_value(house)
    house_hand_display = ", ".join(str(card) for card in house)
    
    if house_total > 21:
        print(f"House busted with {house_hand_display} (Total: {house_total})")
    else:
        print(f"House finishes with {house_hand_display} (Total: {house_total})")

    # Evaluate Player 1
    if p1_remains:
        p1_total = hand_value(p1)
        if p1_total > 21:
            print("Player 1 busted - loses.")
        elif house_total > 21 or p1_total > house_total:
            print("Player 1 wins!")
        elif p1_total == house_total:
            print("Player 1 pushes (ties).")
        else:
            print("Player 1 loses to the house.")

    # Evaluate Player 2
    if p2_remains:
        p2_total = hand_value(p2)
        if p2_total > 21:
            print("Player 2 busted - loses.")
        elif house_total > 21 or p2_total > house_total:
            print("Player 2 wins!")
        elif p2_total == house_total:
            print("Player 2 pushes (ties).")
        else:
            print("Player 2 loses to the house.")
else:
    print("No players left to play against - house does not need to draw.")
