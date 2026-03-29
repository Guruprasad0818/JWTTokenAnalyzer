# GURUPRASAD V | 727823TUCY012
import datetime, json

ROLL_NUMBER = "727823TUCY012"
print(f"[ANALYZE] Roll Number : {ROLL_NUMBER}")
print(f"[ANALYZE] Timestamp   : {datetime.datetime.now()}")
print("[ANALYZE] Generating summary report...\n")

summary = {
    "project": "JWT Token Analyzer",
    "student": "GURUPRASAD V",
    "roll_number": ROLL_NUMBER,
    "analyzed_at": str(datetime.datetime.now()),
    "test_cases": [
        {
            "id": "TC1",
            "description": "Admin role + Weak secret (HS256, secret='secret')",
            "vulnerability": "Weak Secret",
            "severity": "CRITICAL",
            "result": "Secret cracked: 'secret'"
        },
        {
            "id": "TC2",
            "description": "Expired token (exp = yesterday)",
            "vulnerability": "Token Expiry",
            "severity": "MEDIUM",
            "result": "Token is expired — should be rejected by server"
        },
        {
            "id": "TC3",
            "description": "No exp claim, no iss claim, weak secret='test'",
            "vulnerability": "Missing Claims + Weak Secret",
            "severity": "HIGH",
            "result": "Token never expires; secret cracked: 'test'"
        }
    ],
    "summary": "3/3 tokens showed exploitable vulnerabilities. "
               "Weak secrets and missing claims are the most common JWT misconfigurations."
}

print(json.dumps(summary, indent=2))

with open("analysis_report.json", "w") as f:
    json.dump(summary, f, indent=2)

print("\n[ANALYZE] Report saved to analysis_report.json")
