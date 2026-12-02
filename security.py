import time
from logger import log_event
from colorama import Fore, Style

user_data = {}

# 🎯 Risk level
def get_risk_level(risk):
    if risk < 30:
        return "LOW"
    elif risk < 70:
        return "MEDIUM"
    elif risk < 100:
        return "HIGH"
    else:
        return "CRITICAL"

# 🎯 Attack type
def detect_attack_type(user, password):
    if "'" in password or "OR" in password.upper():
        return "SQL INJECTION"
    elif user["attempts"] > 3:
        return "BRUTE FORCE"
    return "NORMAL"

def analyze_behavior(username, password, ip="127.0.0.1"):
    current_time = time.time()

    if username not in user_data:
        user_data[username] = {
            "attempts": 0,
            "last_attempt": current_time,
            "risk": 0,
            "blocked": False
        }

    user = user_data[username]

    # 🔒 BLOCK kontrolü
    if user["blocked"]:
        log_event(f"Blocked access attempt: {username} ({ip})", "BLOCKED")
        return "BLOCKED"

    user["attempts"] += 1

    time_diff = current_time - user["last_attempt"]
    user["last_attempt"] = current_time

    # 🔵 Brute force
    if time_diff < 1:
        user["risk"] += 20
        log_event(f"Brute force attempt: {username} ({ip})", "WARNING")

    # 🔴 SQL Injection
    if "'" in password or "OR" in password.upper():
        user["risk"] += 50
        log_event(f"SQL Injection attempt: {username} ({ip})", "ALERT")

    # 🧠 Pattern analysis
    if user["attempts"] >= 3 and time_diff < 2:
        user["risk"] += 30
        log_event(f"Suspicious behavior: {username} ({ip})", "WARNING")

    # 🟡 ekstra risk
    if user["attempts"] > 5:
        user["risk"] += 10

    # 🎯 Attack type
    attack_type = detect_attack_type(user, password)

    # 📊 Risk level
    risk_level = get_risk_level(user["risk"])

    # 🎨 RENK SEÇİMLERİ
    if attack_type == "SQL INJECTION":
        atk_color = Fore.RED
    elif attack_type == "BRUTE FORCE":
        atk_color = Fore.YELLOW
    else:
        atk_color = Fore.GREEN

    if risk_level == "LOW":
        risk_color = Fore.GREEN
    elif risk_level == "MEDIUM":
        risk_color = Fore.YELLOW
    elif risk_level == "HIGH":
        risk_color = Fore.RED
    else:
        risk_color = Fore.MAGENTA

    # 📊 RENKLİ DASHBOARD
    print(Fore.CYAN + "\n=== SECURITY DASHBOARD ===")
    print(f"{Fore.WHITE}User        : {Fore.GREEN}{username}")
    print(f"{Fore.WHITE}IP Address  : {Fore.YELLOW}{ip}")
    print(f"{Fore.WHITE}Attempts    : {user['attempts']}")
    print(f"{Fore.WHITE}Attack Type : {atk_color}{attack_type}")
    print(f"{Fore.WHITE}Risk Score  : {user['risk']}")
    print(f"{Fore.WHITE}Risk Level  : {risk_color}{risk_level}")
    print(Fore.CYAN + "==========================\n")

    log_event(
        f"{username} ({ip}) → {attack_type} | Risk: {user['risk']} ({risk_level})",
        "INFO"
    )

    # 🔒 BLOCK
    if user["risk"] >= 100:
        user["blocked"] = True
        log_event(f"User blocked: {username} ({ip})", "BLOCKED")
        print(Fore.MAGENTA + "[BLOCKED] User blocked due to high risk!")
        return "BLOCKED"

    return "OK"