from random import shuffle


SUITS = ["♥", "♦", "♠", "♣"]


def create_deck():
    deck = []
    for i in range(2, 11):
        for s in SUITS:
            deck.append({"Rank": str(i), "Suit": s, "Value": i})
    for p in [("J", 11), ("Q", 12), ("K", 13), ("A", 14)]:
        for s in SUITS:
            deck.append({"Rank": p[0], "Suit": s, "Value": p[1]})
    shuffle(deck)
    return deck
    

def deal_card(deck):
    return deck.pop()

