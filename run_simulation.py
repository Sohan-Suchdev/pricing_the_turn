from src.backtest.session import BacktestSession
from src.backtest.visualiser import Visualiser

if __name__ == "__main__":
    sim = BacktestSession(start_capital=10000, safe_floor=5000)
    sim.run(n_hands=500)
    
    viz = Visualiser()
    viz.plot_dashboard()