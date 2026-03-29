# GURUPRASAD V | 727823TUCY012
import datetime, json, os, sys

ROLL_NUMBER = "727823TUCY012"
print(f"[RUN] Roll Number : {ROLL_NUMBER}")
print(f"[RUN] Timestamp   : {datetime.datetime.now()}")
print("[RUN] Executing JWT Token Analyzer tool...\n")

# Add project folder to path and run
sys.path.insert(0, os.path.dirname(__file__))
import tool_main  # noqa: F401 — runs __main__ block on import via exec

exec(open(os.path.join(os.path.dirname(__file__), "tool_main.py")).read().replace(
    'if __name__ == "__main__":', 'if True:'))
