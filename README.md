# FJG-01: The Chronos Engine - Documentation

## How It Works
The **FJG-01 Chronos Engine** is an automated high-frequency trading bot designed for Binance Futures.

### Core Architecture
1.  **Omniscience Layer (`core/omniscience.py`)**: 
    - Connects to Binance via **WebSockets** (using `ccxt`).
    - Streams live price candles (Open, High, Low, Close) in real-time.
2.  **STARK Module (`modules/stark_logic.py`)**:
    - **Trend**: Uses a **Hull Moving Average (HMA)** "River" to determine the dominant flow (Bullish/Bearish).
    - **Momentum**: Uses an **RSI Divergence** detector (detecting when price makes a new low but momentum makes a new high).
    - **Trigger**: If `Divergence == True` AND `Trend == Aligned` AND `Price != Overextended`, it generates a generic **Buy/Sell Signal**.
3.  **Execution Loop (`main.py`)**:
    - Runs infinitely (`while True`).
    - Checks for a new signal every cycle.
    - (Currently configured to print signals; execution logic module to be linked for auto-orders).

---

## ⚠️ Critical Deployment Warning

### "Will it fail if my internet/laptop disconnects?"
**YES.**

The bot is a standard computer program running **locally** on your machine.
*   **If you close the laptop**: The bot stops.
*   **If your WiFi drops**: The bot disconnects from Binance.
*   **If your computer sleeps**: The bot pauses.

### Risks of Local Execution
1.  **Orphaned Trades**: If the bot buys, then your internet cuts out, it **cannot** send a Sell order to close the trade. You could lose the entire position.
2.  **Missed Signals**: It stops scanning while offline.

### The Solution: VPS (Virtual Private Server)
To run a trading bot professionally (24/7/365), you **must** host it on a cloud server.
*   **Examples**: AWS (Amazon), Google Cloud, DigitalOcean, Vultr.
*   **Cost**: ~$5-10/month.
*   **Benefit**: These servers never sleep and have redundant internet connections.

**Recommendation**: Do not trade with significant real money on a local laptop over WiFi.
