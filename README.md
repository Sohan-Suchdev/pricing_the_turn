# Pricing the Turn: Poker as a Stochastic Derivative

**A quantitative finance project modeling Texas Hold'em hands as complex American Options, applying Monte Carlo pricing and Dynamic Risk Management.**

![Performance Dashboard](figures/latest_performance.png)
*(Run `python run_simulation.py` to generate this dashboard locally)*

---

## 1. The Core Concept
In this project, poker is not treated as gambling, but as a game of imperfect information and risk management. This project proves that connection by treating a poker hand as a financial asset.

| Financial Concept | Poker Equivalent | Implementation Strategy |
| :--- | :--- | :--- |
| **Underlying Asset** | **Hand Equity** (Win Prob) | Monte Carlo Simulation (1,000+ paths) |
| **Volatility ($\sigma$)** | **Board Texture** | Variance of Equity distribution |
| **Position Sizing** | **Bet Sizing** | Kelly Criterion ($f^*$) with Utility Function |
| **Risk Control** | **Bankroll Management** | Proportional Surplus (Barrier Method) |

---

## 2. The Mathematics

### A. Pricing Engine (Monte Carlo)
Unlike Black-Scholes, poker has no closed-form solution due to the discrete nature of cards. I built a **Monte Carlo Engine** that:
1. Fixes the known information (My Hand + Board).
2. Simulates the remaining unknown cards (Turn/River/Opponent) $N$ times.
3. Calculates **Fair Value (Equity)** as the convergence of win rates.

$$\text{Equity} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{I}(\text{MyHand}_i > \text{OppHand}_i)$$

### B. Portfolio Sizing (Mean-Variance Kelly)
Instead of a naive Kelly Criterion (which risks ruin due to estimation error), I implemented a **Risk-Adjusted Kelly** based on Mean-Variance Utility. The model penalizes "Wet Boards" (High Volatility) where equity is fragile.

**The Utility Function:**
$$U = \text{Edge} - \frac{\lambda}{2} \sigma^2$$

* Where $\lambda$ is the risk aversion parameter and $\sigma^2$ is the variance of the hand's equity.
* **Result:** The algorithm bets aggressive size on "Dry Boards" (Low Vol) and reduces exposure on "Wet Boards" (High Vol).

### C. Risk Management (Surplus Strategy)
To prevent **Risk of Ruin**, the Bankroll Manager uses a **Proportional Surplus** model. It defines a "Safe Floor" ($B$) that must never be touched.

$$\text{RiskScalar} = \frac{W_t - B}{W_t}$$

* As the Bankroll ($W_t$) approaches the Floor ($B$), the scalar approaches 0.
* **Effect:** This creates a soft landing during drawdowns, ensuring the algorithm never technically goes bankrupt.

---

## 3. Backtest Results

Running a 500-hand simulation against a "Random Walk" opponent yielded:
* **Return:** +160% (Turned $10,000 $\to$ $26,000).
* **Max Drawdown:** < 2%.
* **Alpha Generation:** The strategy correctly identified positive expected value (+EV) situations and exploited them aggressively.

**Visual Analysis (See Dashboard):**
1. **Bankroll Trajectory:** Exhibits positive drift consistent with Geometric Brownian Motion.
2. **Bet Sizing Correlation:** The plot proves the Risk-Adjustment works—higher volatility inputs result in lower capital allocation, even for hands with similar equity.

---

## 4. Limitations & Future Improvements

While the math holds up, the "Market Microstructure" is simplified.

1. **Selection Bias (The Range Problem):**
    * *Current:* The model assumes the opponent holds any random two cards.
    * *Reality:* If an opponent raises, their range tightens (e.g., top 15% of hands).
    * *Improvement:* Implement **Bayesian Inference** to update the opponent's range based on their betting actions.

2. **Game Theory (Exploitability):**
    * *Current:* The bot is "honest" (Bets when ahead, folds when behind).
    * *Reality:* A human would exploit this by bluffing.
    * *Improvement:* Implement a mixed strategy (GTO) that balances value bets with bluffs.

3. **Model Uncertainty:**
    * *Current:* Assumes Monte Carlo equity is the "True Probability."
    * *Improvement:* Use **Fractional Kelly** (e.g., Half-Kelly) to account for uncertainty in the model itself.
