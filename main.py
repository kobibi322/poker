from random import shuffle
from create_game import deal_card, create_deck
from logic import RANKS_BY_PATTERN, check_to_replace, computer_replace_positions, replace_cards, check_winner, end_game


def card_str(card):
    return f'{card["Rank"]}{card["Suit"]}'


def hand_str(hand):
    return " ".join(f"[{i}] {card_str(c)}" for i, c in enumerate(hand, 1))

     
def game_manager():
    print("\n======== Poker ========")
    player_score, computer_score, draw_counter = 0, 0, 0
    for i in range(10):
        deck = create_deck()
        print(f"Hand {i+1} of 10 | Score: You {player_score} - Computer {computer_score}")
        player_hand, computer_hand = [deal_card(deck) for i in range(5)], [deal_card(deck) for i in range(5)]
        print(f"Your hand: {hand_str(player_hand)}")
        choice = input("Replace up to 3 cards (Enter to keep all) > ").split()
        if choice:
            while not check_to_replace(choice):
                print("Invalid choice! Enter up to 3 different positions from 1 to 5.")
                choice = input("Replace up to 3 cards (Enter to keep all) > ").split()
            replace_cards(choice, player_hand, deck)
        cards_index = computer_replace_positions(computer_hand)
        replace_cards(cards_index, computer_hand, deck)
        print(f"Cards replaced: you {len(choice)}, computer {len(cards_index)}.")
        print(f"Your final hand: {hand_str(player_hand)}")
        print(f"Computer hand: {hand_str(computer_hand)}")
        winner = check_winner(player_hand, computer_hand)
        if winner == "You":
            player_score += 1
            print("You win the hand!")
        elif winner == "Computer":
            computer_score += 1
            print("Computer wins the hand!")
        else:
            draw_counter += 1
            print("It's a draw!")
        print(f"Score: You {player_score} - Computer {computer_score}")
        if end_game(player_score, computer_score, draw_counter):
            break

   
if __name__ == "__main__":      
    game_manager()
