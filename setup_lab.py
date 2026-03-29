# GURUPRASAD V | 727823TUCY012
import subprocess, sys, datetime

ROLL_NUMBER = "727823TUCY012"
print(f"[SETUP] Roll Number : {ROLL_NUMBER}")
print(f"[SETUP] Timestamp   : {datetime.datetime.now()}")
print("[SETUP] Installing required packages...")

packages = ["PyJWT", "cryptography"]
for pkg in packages:
    result = subprocess.run([sys.executable, "-m", "pip", "install", pkg],
                            capture_output=True, text=True)
    status = "OK" if result.returncode == 0 else "FAILED"
    print(f"  [{status}] {pkg}")

print("[SETUP] Lab environment ready.")
