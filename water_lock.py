import csv
import random
from datetime import datetime

LOG_FILE = "/tmp/water_log.csv"

a = random.randint(1, 20)
b = random.randint(1, 20)
answer = a + b

print("Drink some water! Solve this to unlock your terminal:")
while True:
    try:
        user_input = input(f"{a} + {b} = ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nSolve the math problem first!")
        continue

    if user_input == str(answer):
        with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([datetime.now().isoformat(timespec="seconds")])
        print("Unlocked!")
        break
    else:
        print("Try again.")

