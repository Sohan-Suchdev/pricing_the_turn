from src.simulator.deck import Deck
from src.simulator.evaluator import Evaluator
from src.simulator.card import Card
import copy
import random

class MonteCarloEngine:
    def __init__(self):
        self.deck = Deck()
        self.evaluator = Evaluator()

    def calculate_equity(self, my_hand, current_board, iterations=1000):
        wins = 0
        ties = 0

        cards_to_deal = 5 - len(current_board)

        base_deck = Deck()
        known_cards = my_hand + current_board
        
        base_deck.cards = [c for c in base_deck.cards if c not in known_cards]

        for _ in range(iterations):
            sim_deck_cards = base_deck.cards[:] # Fast list copy
            
            random.shuffle(sim_deck_cards)
            
            opp_hand = [sim_deck_cards.pop(), sim_deck_cards.pop()]

            sim_board = current_board + sim_deck_cards[:cards_to_deal]

            my_score = self.evaluator.evaluate(my_hand, sim_board)
            opp_score = self.evaluator.evaluate(opp_hand, sim_board)

            if my_score > opp_score:
                wins += 1
            elif my_score == opp_score:
                ties += 1
        
        # Equity = (Wins + 0.5 * Ties) / Total Runs
        equity = (wins + (0.5 * ties)) / iterations
        return equity