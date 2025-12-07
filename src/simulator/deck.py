# src/simulator/deck.py
import random
from src.simulator.card import Card

class Deck:

    def __init__(self):
        self.cards = []
        self._build()

    def _build(self):
        for suit in Card.SUITS:
            for rank in Card.RANKS.keys():
                self.cards.append(Card(rank, suit))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, n=1):
        if len(self.cards) < n:
            raise ValueError("Not enough cards left in the deck.")
        
        dealt_cards = []
        for _ in range(n):
            dealt_cards.append(self.cards.pop())
        return dealt_cards

    def __len__(self):
        return len(self.cards)

    def reset(self):
        self.cards = []
        self._build()
        self.shuffle()