from collections import Counter
from src.simulator.card import Card

class Evaluator:
    HIGH_CARD = 0
    PAIR = 1
    TWO_PAIR = 2
    TRIPS = 3
    STRAIGHT = 4
    FLUSH = 5
    FULL_HOUSE = 6
    QUADS = 7
    STRAIGHT_FLUSH = 8

    def evaluate(self, hole_cards, board_cards):
        all_cards = hole_cards + board_cards
        all_cards.sort(key=lambda x: x.rank, reverse=True)
        
        flush_cards = self._get_flush(all_cards)
        
        straight_cards = self._get_straight(all_cards)
        
        if flush_cards and straight_cards:
            sf_cards = self._get_straight(flush_cards)
            if sf_cards:
                return (self.STRAIGHT_FLUSH, [c.rank for c in sf_cards])

        if count_groups := self._get_rank_counts(all_cards):
            if count_groups[0][1] == 4:
                kickers = [r for r, c in count_groups if r != count_groups[0][0]]
                return (self.QUADS, [count_groups[0][0]] + kickers[:1])
                
            if count_groups[0][1] == 3 and len(count_groups) > 1 and count_groups[1][1] >= 2:
                return (self.FULL_HOUSE, [count_groups[0][0], count_groups[1][0]])
        
            if flush_cards:
                return (self.FLUSH, [c.rank for c in flush_cards[:5]])
            
            if straight_cards:
                return (self.STRAIGHT, [c.rank for c in straight_cards])
            
            if count_groups[0][1] == 3:
                kickers = [r for r, c in count_groups if r != count_groups[0][0]]
                return (self.TRIPS, [count_groups[0][0]] + kickers[:2])
            
            if count_groups[0][1] == 2 and len(count_groups) > 1 and count_groups[1][1] == 2:
                kickers = [r for r, c in count_groups if r not in (count_groups[0][0], count_groups[1][0])]
                return (self.TWO_PAIR, [count_groups[0][0], count_groups[1][0]] + kickers[:1])

            if count_groups[0][1] == 2:
                kickers = [r for r, c in count_groups if r != count_groups[0][0]]
                return (self.PAIR, [count_groups[0][0]] + kickers[:3])

        return (self.HIGH_CARD, [c.rank for c in all_cards[:5]])

    def _get_flush(self, cards):
        suit_counts = Counter([c.suit for c in cards])
        for suit, count in suit_counts.items():
            if count >= 5:
                return [c for c in cards if c.suit == suit]
        return None

    def _get_straight(self, cards):
        unique_ranks = sorted(list(set([c.rank for c in cards])), reverse=True)
        
        # Handle Ace low straight 
        if 14 in unique_ranks:
            unique_ranks.append(1)

        for i in range(len(unique_ranks) - 4):
            current = unique_ranks[i]
            if unique_ranks[i+4] == current - 4:
                top_rank = unique_ranks[i]
                # Special case: 5-high straight (5-4-3-2-A)
                if top_rank == 5 and unique_ranks[i+4] == 1:
                     return [Card(5,'s'), Card(4,'s'), Card(3,'s'), Card(2,'s'), Card(14,'s')] # Dummy suits
                
                return [Card(r, 's') for r in range(top_rank, top_rank-5, -1)]
        return None

    def _get_rank_counts(self, cards):
        counts = Counter([c.rank for c in cards])
        sorted_counts = sorted(counts.items(), key=lambda x: (x[1], x[0]), reverse=True)
        return sorted_counts