class KellyCriterion:
    # Calculates optimal bet sizing using Mean-Variance Optimization.

    @staticmethod
    def calculate_fraction(equity, pot_odds, volatility=0.0, risk_aversion=2.0):
        if pot_odds == 0:
            return 1.0

        # Calculate Raw Expected Value
        # EV = (Win% * Total_Return) - Cost
        # E = p(b+1) - 1
        raw_edge = (equity * (pot_odds + 1)) - 1

        # Apply Mean-Variance Penalty
        # Utility = Edge - (Lambda * Variance)
        variance = volatility ** 2
        penalty = risk_aversion * variance
        
        adjusted_edge = raw_edge - penalty

        #  New Kelly Fraction
        # f* = Adjusted_Edge / Odds
        if adjusted_edge <= 0:
            return 0.0
            
        f_star = adjusted_edge / pot_odds
        
        return min(1.0, f_star)