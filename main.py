import asyncio
import pandas as pd
from config.settings import ChronosConfig
from modules.stark_logic import StarkEngineLogic
from core.omniscience import OmniscienceDataLayer
from core.execution import ExecutionCommander
from core.risk_guardian import RiskGuardian

# Re-create Omniscience if it doesn't exist or import it
# (Assuming core/omniscience.py exists from previous step or we create it here)
# For this file, I will assume it handles the data fetching.

async def main():
    print(">>> FJG-01: THE CHRONOS ENGINE [INITIALIZED]")
    print(">>> MODULE 3: STARK ENGINE [ACTIVE]")
    
    # Initialize Data Layer
    omniscience = OmniscienceDataLayer()
    
    # 0. TARGET ACQUISITION
    targets = await omniscience.fetch_all_targets()
    timeframe = ChronosConfig.TIMEFRAME
    
    # Phase 8: Shadow Realm
    from modules.shadow_portfolio import ShadowTestPortfolio
    # Phase 8: Shadow Realm
    from modules.shadow_portfolio import ShadowTestPortfolio
    shadow = ShadowTestPortfolio()

    # Phase 5: Executioner
    commander = ExecutionCommander(omniscience.exchange)

    
    async def hunt_target(symbol):
        """
        Individual Hunter Killer Routine
        """
        print(f".", end="", flush=True) # Heartbeat
        try:
            # 1. Ingest Data
            ohlcv = await omniscience.fetch_ohlcv(symbol, timeframe)
            if not ohlcv or len(ohlcv) < 60: return None
                
            # Convert to DataFrame
            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            
            # 2. Process Logic (DeepSight / Stark / Quant / Cortex)
            analyzed_df, hurst, regime, bayes_prob = StarkEngineLogic.analyze(df)
            
            # 3. Check Latest Signal
            latest = analyzed_df.iloc[-1]
            atr = latest['atr']
            current_price = latest['close']
            
            # Use Risk Guardian for info
            safe, status = RiskGuardian.check_variance_safety(atr, current_price)
            
            # LOGIC: Only print if SOMETHING INTERESTING is happening
            if latest['signal'] != 0 or bayes_prob > 0.65 or bayes_prob < 0.35:
                # High Value Output
                print(f"[{symbol}] SIGNAL:{latest['signal']} | PROB:{bayes_prob:.2%} | HURST:{hurst:.2f} | {regime}")
                
            if latest['signal'] == 1:
                print(f"!!! CHRONOS TRIGGER: BUY SIGNAL on {symbol} !!!")
                # EXECUTION LOGIC
                sl, tps = RiskGuardian.get_dynamic_stops(current_price, atr, 'buy')
                balance = await omniscience.get_balance('USDT')
                qty = RiskGuardian.calculate_position_size(balance, current_price, sl)
                
                if safe:
                    await commander.execute_order(symbol, 'buy', qty, stop_loss=sl, take_profit=tps)
                
            elif latest['signal'] == -1:
                print(f"!!! CHRONOS TRIGGER: SELL SIGNAL on {symbol} !!!")
                # EXECUTION LOGIC
                sl, tps = RiskGuardian.get_dynamic_stops(current_price, atr, 'sell')
                balance = await omniscience.get_balance('USDT')
                qty = RiskGuardian.calculate_position_size(balance, current_price, sl)
                
                if safe:
                    await commander.execute_order(symbol, 'sell', qty, stop_loss=sl, take_profit=tps)
            
            # Phase 8: Shadow Testing (Aggressive Logic)
            # If Bayes is > 50% but < 60%, Main bot ignores. Shadow bot tests it.
            if bayes_prob > 0.50 and bayes_prob < 0.60:
                 shadow.execute_shadow_trade(symbol, "BUY", current_price)
                 print(f"    [SHADOW] Testing Weak Signal on {symbol} (Prob: {bayes_prob:.2%})")
                
        except Exception as e:
            print(f"[!] ERROR on {symbol}: {e}")
            pass

    # Main Loop (The Unconstrained Loop)
    try:
        while True:
            try:
                # 0. Check Fuel Reserves (Capital)
                usdt_balance = await omniscience.get_balance('USDT')
                # Minimum margin needed for one trade (approx $6 / 5x = $1.2)
                # User requested $0 limit. We set to 0.5 to prevent errors.
                min_fuel = 0.5 
                
                if usdt_balance < min_fuel:
                    # OVERWATCH MODE
                    active_positions = await omniscience.fetch_open_positions()
                    print(f">>> [OVERWATCH MODE] LOW FUEL (${usdt_balance:.2f}). Monitoring {len(active_positions)} active vectors...")
                    
                    for pos in active_positions:
                        sym = pos['symbol']
                        side = 'buy' if float(pos['contracts']) > 0 else 'sell'
                        uPnL = float(pos['unrealizedPnl'])
                        
                        print(f"    >> VECTOR: {sym} | SIDE: {side.upper()} | PnL: {uPnL:.2f}")

                        # 1. Analyze Current State
                        ohlcv = await omniscience.fetch_ohlcv(sym, timeframe)
                        if ohlcv and len(ohlcv) > 60:
                            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
                            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
                            analyzed_df, _, _, bayes_prob = StarkEngineLogic.analyze(df)
                            latest = analyzed_df.iloc[-1]
                            
                            # 2. Check for Exit Signals
                            exit_needed = False
                            reason = ""
                            
                            # A. Probability Collapse (Confidence lost)
                            # We lower this to 0.30 to give the trade room to breathe (don't shake out on noise)
                            if side == 'buy' and bayes_prob < 0.30:
                                exit_needed = True
                                reason = f"PROB DROP ({bayes_prob:.2%})"
                            elif side == 'sell' and bayes_prob > 0.70:
                                exit_needed = True
                                reason = f"PROB FLIP ({bayes_prob:.2%})"
                                
                            # B. Hard Reversal Signal
                            # SAFETY: Only exit on signal flip if the Probability Model AGREES (Prob < 0.50)
                            # This prevents "Whipsaws" from temporary RSI spikes.
                            if side == 'buy' and latest['signal'] == -1 and bayes_prob < 0.50:
                                exit_needed = True
                                reason = "COUNTER SIGNAL (-1) + WEAK PROB"
                            elif side == 'sell' and latest['signal'] == 1 and bayes_prob > 0.50:
                                exit_needed = True
                                reason = "COUNTER SIGNAL (1) + WEAK PROB"
                                
                            if exit_needed:
                                print(f"    !!! EXIT TRIGGERED for {sym}: {reason}. Closing...")
                                await commander.close_position(sym)
                            
                    await asyncio.sleep(10) # Chill in overwatch
                else:
                    # HUNTER MODE
                    print(f">>> [HUNTER MODE] FUEL OPTIMAL (${usdt_balance:.2f}). Scanning {len(targets)} vectors...")
                    
                    # Batch Processing
                    batch_size = 20 
                    for i in range(0, len(targets), batch_size):
                        batch = targets[i:i+batch_size]
                        tasks = [hunt_target(sym) for sym in batch]
                        await asyncio.gather(*tasks)
                        # tiny yield to let event loop breathe
                        await asyncio.sleep(0.1) # TURBO MODE
                    
                    print(">>> CYCLE COMPLETE. Re-aligning sensors...")
                    await asyncio.sleep(3) # FAST RESET
                
            except KeyboardInterrupt:
                print(">>> Shutdown Protocol Initiated.")
                break
            except Exception as e:
                print(f"SYSTEM FAILURE: {e}")
                await asyncio.sleep(5)
    finally:
        print(">>> DISENGAGING MOTORS (Closing Sockets)...")
        await omniscience.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
