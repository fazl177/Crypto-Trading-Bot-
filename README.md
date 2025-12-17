FJG-01: The Chronos Engine

The FJG-01 Chronos Engine is an advanced, automated high-frequency trading bot engineered for Binance Futures. It is designed to act as an autonomous trader that adapts to market conditions using a multi-layered decision matrix.

Core Capabilities:
Dual Operating Modes:
🏹 Hunter Mode: When capital is available, it aggressively scans the market in batches using asynchronous processing to identify high-probability setups.
🛡️ Overwatch Mode: When fully invested, it shifts focus to monitoring active positions, ready to execute precision exits if the statistical probability of a trade degrades or signals reverse.
The Brain: Stark Engine Logic
The bot doesn't just look at one indicator; it fuses multiple data streams:

Trend & Momentum: Combines Hull Moving Averages (HMA) with RSI Divergence to find the "River" of the market.
Statistical AI: Uses Bayesian Probability models to assign a confidence score (0-100%) to every trade.
Market Regime Detection: Identifies if the market is trending, ranging, or chaotic.
Safety Systems:
Risk Guardian: A dedicated module that calculates dynamic position sizes, Stop Losses, and Take Profits based on real-time volatility (ATR). It creates a "Variance Shield" to prevent trading during unsafe volatility spikes.
Shadow Realm: An internal paper-trading simulator that tests aggressive strategies on live data without risking real money, allowing the bot to "learn" from weaker signals.
It is currently set up as a local Python application that connects via the Omniscience Data Layer (WebSockets) for real-time decision making.
