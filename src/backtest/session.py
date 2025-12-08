import csv
import random
import os
from datetime import datetime
from src.simulator.deck import Deck
from src.simulator.evaluator import Evaluator
from src.pricing.monte_carlo import MonteCarloEngine
from src.bankroll.kelly import KellyCriterion
from src.bankroll.manager import BankrollManager

class BacktestSession:
    def __init__(self, start_capital=10000, safe_floor=2000):
        self.bankroll = BankrollManager(initial_capital=start_capital, safe_floor=safe_floor)
        self.engine = MonteCarloEngine()
        self.evaluator = Evaluator()
        
        self.results_dir = "results"
        os.makedirs(self.results_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file = os.path.join(self.results_dir, f"session_{timestamp}.csv")
        
        with open(self.log_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                "Hand_ID", "Capital", "My_Hand", "Board", 
                "Equity", "Volatility", "Kelly_Fraction", 
                "Bet_Size", "Outcome", "PnL"
            ])

    def run(self, n_hands=100):
        print(f"--- Starting Backtest ({n_hands} hands) ---")
        
        deck = Deck()
        
        for i in range(1, n_hands + 1):
            deck.reset()
            my_hand = deck.deal(2)
            board = deck.deal(4) 
            
            pot_size = 100
            call_cost = 50
            pot_odds = pot_size / call_cost 
            
            equity = self.engine.calculate_equity(my_hand, board, iterations=1000)
            
            volatility = 0.2 
            
            raw_kelly = KellyCriterion.calculate_fraction(equity, pot_odds, volatility)
            
            risk_scalar = self.bankroll.get_risk_adjustment_factor()
            final_fraction = raw_kelly * risk_scalar
            
            if final_fraction > 0:
                wager = call_cost
            else:
                wager = 0

            river = deck.deal(1)
            full_board = board + river
            
            opp_hand = deck.deal(2)
            
            my_score = self.evaluator.evaluate(my_hand, full_board)
            opp_score = self.evaluator.evaluate(opp_hand, full_board)
            
            pnl = 0
            outcome = "FOLD"
            
            if wager > 0:
                if my_score > opp_score:
                    outcome = "WIN"
                    pnl = pot_size 
                elif my_score < opp_score:
                    outcome = "LOSS"
                    pnl = -wager 
                else:
                    outcome = "TIE"
                    pnl = 0 
            
            self.bankroll.update(pnl)
            
            with open(self.log_file, 'a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([
                    i, round(self.bankroll.current_capital, 2),
                    f"{my_hand}", f"{board}",
                    round(equity, 3), volatility, round(final_fraction, 3),
                    wager, outcome, pnl
                ])

            if self.bankroll.current_capital <= self.bankroll.safe_floor:
                print(f"BANKRUPTCY BARRIER HIT AT HAND {i}")
                break

        print(f"--- Simulation Complete ---")
        print(f"Final Capital: ${self.bankroll.current_capital:.2f}")
        print(f"Log saved to: {self.log_file}")