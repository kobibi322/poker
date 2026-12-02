from collections import Counter
from create_game import SUITS, deal_card


# (1, 3): 1 pair, (2, 1): 2 pairs, (1, 2): three of a kind, (2, 0): full house, (1, 1): four of a kind
RANKS_BY_PATTERN = {(1, 3): 1, (2, 1): 2, (1, 2): 3, (2, 0): 5, (1, 1): 6}


def check_to_replace(choice):
    if len(choice) > 3:
        return False
    options = ["1", "2", "3", "4", "5"]
    for c in choice:
        if not c in options:
            return False
        options.remove(c)  
    return True
  

def replace_cards(choice, hand, deck):
    for c in choice:
        hand[int(c) - 1] = deal_card(deck)
        
        
def computer_replace_positions(hand):
    ranks = [c["Value"] for c in hand]
    counts = Counter(ranks)
    singles = [i for i, r in enumerate(ranks, 1) if counts[r] == 1]
    singles.sort(key=lambda i: ranks[i - 1])
    return singles[:3]
        

def singles_not_singles(hand):
    counts = Counter(c["Value"] for c in hand)
    singles = sorted(r for r, n in counts.items() if n == 1)
    not_singles = sorted(((r, n) for r, n in counts.items() if n > 1), key=lambda x: (x[1], x[0]))
    return singles, not_singles    
        

def check_rank(hand, not_singles, singles):
    pattern = (len(not_singles), len(singles))
    if pattern in RANKS_BY_PATTERN:
        return RANKS_BY_PATTERN[pattern]
    return 4 if len({c["Suit"] for c in hand}) == 1 else 0


def check_parts_winner(player_part, computer_part):
    for p, c in zip(reversed(player_part), reversed(computer_part)):
        if p > c:
            return "You"
        if p < c:
            return "Computer"
    return "No one"


def check_winner(player_hand, computer_hand):
    p_singles, p_not = singles_not_singles(player_hand)
    c_singles, c_not = singles_not_singles(computer_hand)
    p_rank = check_rank(player_hand, p_not, p_singles)
    c_rank = check_rank(computer_hand, c_not, c_singles)
    if p_rank != c_rank:
        return "You" if p_rank > c_rank else "Computer"
    winner = check_parts_winner(p_not, c_not)
    if winner == "No one":
        winner = check_parts_winner(p_singles, c_singles)
    return winner


def end_game(player_score, computer_score, draw_counter):
    return True if player_score > (10 - draw_counter) / 2 or computer_score > (10 - draw_counter) / 2  else False
    