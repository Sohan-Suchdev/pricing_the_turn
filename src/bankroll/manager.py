class BankrollManager:
    # Manages capital using the 'Proportional Surplus' method.


    def __init__(self, initial_capital=10000.0, safe_floor=500.0):
        self.current_capital = initial_capital
        self.safe_floor = safe_floor
        self.history = [initial_capital]
        self.peak_capital = initial_capital
        
    def update(self, amount_won_or_lost):
        self.current_capital += amount_won_or_lost
        
        if self.current_capital > self.peak_capital:
            self.peak_capital = self.current_capital
        
        self.history.append(self.current_capital)

    def get_risk_adjustment_factor(self):
        # Formula: (Wealth - Barrier) / Wealth

        if self.current_capital <= self.safe_floor:
            return 0.0 
            
        # The Surplus Strategy
        surplus = self.current_capital - self.safe_floor
        risk_scalar = surplus / self.current_capital
        
        return max(0.0, risk_scalar)