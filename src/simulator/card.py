# src/simulator/card.py

class Card:
    SUITS = ['s', 'h', 'd', 'c']
    RANKS = {
        2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9', 
        10: 'T', 11: 'J', 12: 'Q', 13: 'K', 14: 'A'
    }
    
    def __init__(self, rank: int, suit: str):
        if suit not in self.SUITS:
            raise ValueError(f"Invalid suit: {suit}")
        if rank not in self.RANKS:
            raise ValueError(f"Invalid rank: {rank}")
            
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        return f"{self.RANKS[self.rank]}{self.suit}"

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __lt__(self, other):
        if self.rank == other.rank:
            return self.SUITS.index(self.suit) < self.SUITS.index(other.suit)
        return self.rank < other.rank

    @staticmethod
    def from_str(card_str):
        rank_char = card_str[0]
        suit = card_str[1]
        
        # Reverse lookup for rank
        inv_ranks = {v: k for k, v in Card.RANKS.items()}
        rank = inv_ranks.get(rank_char)
        
        if not rank:
            raise ValueError(f"Invalid card string: {card_str}")
            
        return Card(rank, suit)