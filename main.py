from database import create_db, check_user
from security import analyze_behavior
from logger import log_event
import random


# 🎯 basit fake IP üretimi (sunumda çok işe yarar 🔥)
def generate_ip():
    return f"192.168.{random.randint(0,255)}.{random.randint(1,254)}"


def login():
    print("\n--- LOGIN ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    ip = generate_ip()

    log_event(f"Login attempt: {username} ({ip})", "INFO")

    # 🔥 davranış analizi
    status = analyze_behavior(username, password, ip)

    if status == "BLOCKED":
        print("[BLOCKED] Access denied!")
        log_event(f"Blocked login attempt: {username} ({ip})", "BLOCKED")
        return

    user = check_user(username, password)

    if user:
        print("[✔] Login successful!")
        log_event(f"SUCCESS: {username} ({ip})", "INFO")
    else:
        print("[✘] Login failed!")
        log_event(f"FAIL: {username} ({ip})", "WARNING")


def main():
    create_db()

    print("\n=== SMART SECURITY SYSTEM ===")
    print("System initialized...\n")

    while True:
        print("1. Login")
        print("2. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            login()
        elif choice == "2":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()