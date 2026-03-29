# JWT Token Analyzer — SKCT Cybersecurity Lab

**Student:** GURUPRASAD V  
**Roll Number:** 727823TUCY012  
**Repo:** hacker-skct-727823TUCY012  
**Project Folder:** SKCT_727823TUCY012_JWTTokenAnalyzer

---

## Overview

JWT Token Analyzer is a Python-based security tool that detects common vulnerabilities in JSON Web Tokens (JWTs). It performs three types of attacks/analysis:

1. **Algorithm None Attack** — Detects if a token uses `alg: none` (unsigned)
2. **Weak Secret Brute-Force** — Tries common passwords to crack the HMAC signing secret
3. **Claims & Expiry Analysis** — Checks for missing/expired claims and privilege escalation

---

## Project Structure

```
SKCT_727823TUCY012_JWTTokenAnalyzer/
├── tool_main.py              # Core analyzer (Component A)
├── setup_lab.py              # Stage 1: Install dependencies
├── run_tool.py               # Stage 2: Execute tool
├── analyze_results.py        # Stage 3: Generate report
├── pipeline_727823TUCY012.yml
├── requirements.txt
├── JWT_Analyzer_Demo.ipynb   # Jupyter demo notebook
└── README.md
```

---

## Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/hacker-skct-727823TUCY012.git
cd hacker-skct-727823TUCY012/SKCT_727823TUCY012_JWTTokenAnalyzer

# 2. Install dependencies
python3 setup_lab.py

# 3. Run the tool
python3 run_tool.py

# 4. Generate analysis report
python3 analyze_results.py
```

---

## Test Cases

| ID  | Token Description               | Vulnerability        | Severity | Result                        |
|-----|---------------------------------|----------------------|----------|-------------------------------|
| TC1 | Admin role, weak secret         | Weak HMAC Secret     | CRITICAL | Secret cracked: `secret`      |
| TC2 | Expired token (yesterday)       | Token Expiry         | MEDIUM   | Token expired — rejected      |
| TC3 | No `exp`, no `iss`, weak secret | Missing Claims       | HIGH     | Never expires; secret: `test` |

---

## Pipeline

```bash
python3 setup_lab.py
python3 run_tool.py
python3 analyze_results.py
```

Defined in: `pipeline_727823TUCY012.yml`

---

## Environment

- OS: Kali Linux (VirtualBox VM)
- Python: 3.x
- Libraries: PyJWT, cryptography

---

> All testing performed on isolated VMs. No real systems were targeted.
