import pandas as pd
import matplotlib.pyplot as plt
import glob
import os

class Visualiser:
    def __init__(self, results_dir="results", figures_dir="figures"):
        self.results_dir = results_dir
        self.figures_dir = figures_dir
        os.makedirs(self.figures_dir, exist_ok=True)

    def load_latest_session(self):
        """Finds the most recent CSV file in the results folder."""
        list_of_files = glob.glob(f'{self.results_dir}/*.csv') 
        if not list_of_files:
            raise FileNotFoundError("No CSV results found! Run a simulation first.")
        
        latest_file = max(list_of_files, key=os.path.getctime)
        print(f"Loading data from: {latest_file}")
        return pd.read_csv(latest_file)

    def plot_dashboard(self):
        df = self.load_latest_session()

        plt.style.use('bmh') 
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        fig.suptitle('Algorithmic Poker Strategy: Performance Report', fontsize=16)

        # Bankroll Growth (The "Equity Curve")
        axes[0, 0].plot(df['Hand_ID'], df['Capital'], color='green', linewidth=2)
        axes[0, 0].set_title('Bankroll Trajectory (Geometric Brownian Motion)')
        axes[0, 0].set_xlabel('Hand #')
        axes[0, 0].set_ylabel('Capital ($)')
        axes[0, 0].grid(True, alpha=0.3)

        # Drawdown Chart (Risk Management)
        peak = df['Capital'].cummax()
        drawdown = (df['Capital'] - peak) / peak
        axes[0, 1].fill_between(df['Hand_ID'], drawdown, 0, color='red', alpha=0.3)
        axes[0, 1].set_title('Drawdown Profile')
        axes[0, 1].set_ylabel('% Drawdown')
        axes[0, 1].set_xlabel('Hand #')

        # Kelly Fraction vs. Volatility 
        sc = axes[1, 0].scatter(df['Volatility'], df['Kelly_Fraction'], 
                                c=df['Equity'], cmap='viridis', alpha=0.7)
        plt.colorbar(sc, ax=axes[1, 0], label='Equity (Win %)')
        axes[1, 0].set_title('Bet Sizing Logic (Kelly vs Vol)')
        axes[1, 0].set_xlabel('Board Volatility')
        axes[1, 0].set_ylabel('Bet Fraction (Kelly)')

        # Equity Distribution
        axes[1, 1].hist(df['Equity'], bins=20, color='blue', alpha=0.6, edgecolor='black')
        axes[1, 1].set_title('Distribution of Hand Equity')
        axes[1, 1].set_xlabel('Equity (Win Prob)')
        axes[1, 1].set_ylabel('Frequency')

        plt.tight_layout(rect=[0, 0.03, 1, 0.95])
        
        output_path = os.path.join(self.figures_dir, 'latest_performance.png')
        plt.savefig(output_path, dpi=300)
        print(f"Dashboard saved to: {output_path}")
        #plt.show()