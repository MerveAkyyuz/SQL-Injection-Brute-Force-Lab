from datetime import datetime
from colorama import Fore, Style, init

# colorama başlat
init(autoreset=True)

LOG_FILE = "logs.txt"

def log_event(event, level="INFO"):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_message = f"[{time}] [{level}] {event}\n"

    # DOSYA (UTF-8 önemli!)
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(log_message)

    # RENKLİ + EMOJİ TERMINAL
    if level == "ALERT":
        print(Fore.RED + f"[🚨 ALERT] {event}")
    elif level == "WARNING":
        print(Fore.YELLOW + f"[⚠ WARNING] {event}")
    elif level == "BLOCKED":
        print(Fore.MAGENTA + f"[⛔ BLOCKED] {event}")
    else:
        print(Fore.GREEN + f"[INFO] {event}")