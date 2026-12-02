# SQL Injection & Brute Force Detection System

**A Python-Based Cybersecurity Simulation and Risk Analysis System**

## Overview

This project is a Python-based cybersecurity simulation designed to demonstrate SQL Injection detection, brute-force attack identification, suspicious login behavior analysis, and risk-based access blocking.

The system simulates login attempts in a controlled environment, analyzes user behavior, assigns risk scores, identifies potential attack patterns, and blocks users when a critical risk threshold is reached.

It combines SQLite database operations, behavioral analysis, and event logging to demonstrate fundamental cybersecurity concepts.

## Features

- **SQL Injection Detection:** Identifies suspicious login inputs using predefined pattern checks.
- **Brute Force Detection:** Detects repeated and rapid login attempts.
- **Behavioral Analysis:** Evaluates login behavior based on attempt frequency and suspicious input patterns.
- **Risk Scoring:** Assigns numerical risk scores to suspicious activities.
- **Risk Classification:** Categorizes detected behavior into four levels: LOW, MEDIUM, HIGH, and CRITICAL.
- **Automatic Blocking:** Blocks users when their risk score reaches the defined critical threshold.
- **Login Simulation:** Simulates login attempts using generated private IP addresses.
- **Event Logging:** Records login attempts, authentication results, suspicious activities, and blocked access events.
- **Terminal Security Dashboard:** Displays usernames, simulated IP addresses, attack types, attempt counts, and risk levels with colored terminal output.
- **SQLite Integration:** Uses a local SQLite database for user authentication.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SQLite3 | Database management |
| Colorama | Colored terminal output |
| Random | Simulated IP address generation |
| Datetime | Timestamp generation |
| Time | Time-based behavioral analysis |

## Project Structure

```text
SQL-Injection-Brute-Force-Lab/
│
├── main.py           # Main application and login simulation
├── security.py       # Attack detection and risk analysis
├── database.py       # SQLite database operations
├── logger.py         # Security event logging
├── requirements.txt  # Project dependencies
├── .gitignore        # Excluded files and directories
└── README.md         # Project documentation
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/MerveAkyyuz/SQL-Injection-Brute-Force-Lab.git
```

### 2. Navigate to the project directory

```bash
cd SQL-Injection-Brute-Force-Lab
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

The SQLite database is initialized automatically when the application starts.

## Risk Analysis

The system evaluates login behavior and assigns risk scores according to predefined rules.

| Risk Level | Risk Score |
|---|---:|
| LOW | Below 30 |
| MEDIUM | 30–69 |
| HIGH | 70–99 |
| CRITICAL | 100 or above |

When the risk score reaches 100, the system blocks further login attempts for the affected user during the current application session.

## Detection Mechanisms

### 1. SQL Injection Detection

The application checks login input for predefined suspicious patterns, including quotation marks and SQL-related `OR` expressions.

The database authentication function intentionally uses a vulnerable SQL query to demonstrate SQL Injection behavior in a controlled educational environment.

### 2. Brute Force Detection

The system evaluates login attempt frequency and identifies rapid repeated attempts.

Repeated suspicious behavior increases the user's risk score and can eventually trigger automatic blocking.

### 3. Behavioral Risk Analysis

The application combines several indicators:

- Login attempt frequency
- Time intervals between attempts
- Suspicious input patterns
- Repeated authentication failures

These indicators contribute to the overall risk score.

## Security Considerations

**Educational Use Only**

This project intentionally includes a vulnerable SQL authentication query to demonstrate SQL Injection concepts.

- Do not deploy this application in a production environment.
- Do not use real credentials or sensitive personal information.
- The default demonstration account is not secure.
- Generated IP addresses are simulated private IP addresses, not actual client network addresses.
- Detection mechanisms are rule-based demonstrations, not a complete intrusion detection system.

## Limitations

- Attack detection relies on predefined patterns rather than advanced threat detection techniques.
- Behavioral information is maintained in memory and resets when the application restarts.
- IP addresses are randomly generated for simulation purposes.
- Risk scores are based on predefined rules and thresholds.
- The application is a terminal-based educational prototype.

## Future Improvements

- Advanced SQL Injection pattern recognition
- More sophisticated brute-force detection
- IP-based tracking and rate limiting
- Persistent behavioral analysis
- Improved authentication security
- Graphical security monitoring dashboard
- Detailed security analytics and reporting

## Author

**Merve Akyüz**

Information Systems Engineering Student

[GitHub Profile](https://github.com/MerveAkyyuz)

---

*Developed as an academic cybersecurity project exploring SQL Injection, brute-force detection, behavioral analysis, and risk-based access control.*
