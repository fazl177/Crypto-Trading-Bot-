import sys
import os

print(">>> VERIFYING BUILD INTEGRITY...")
try:
    from config.settings import ChronosConfig
    print("[OK] Settings")
    from core.omniscience import OmniscienceDataLayer
    print("[OK] Omniscience")
    from core.risk_guardian import RiskGuardian
    print("[OK] RiskGuardian")
    from core.execution import ExecutionCommander
    print("[OK] ExecutionCommander")
    from modules.stark_logic import StarkEngineLogic
    print("[OK] StarkLogic")
    print(">>> BUILD SUCCESSFUL.")
except Exception as e:
    print(f"!!! BUILD FAILURE: {e}")
    sys.exit(1)
