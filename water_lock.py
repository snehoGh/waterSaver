import csv
import random
import sys
from datetime import datetime

LOG_FILE = "/tmp/water_log.csv"

level = sys.argv[1] if len(sys.argv) > 1 else "easy"

if level == "hard":
    max_num = 100
elif level == "medium":
    max_num = 50
else:
    max_num = 20

a = random.randint(1, max_num)
b = random.randint(1, max_num)
answer = a + b

print(f"Drink some water! ({level}) Solve this to unlock your terminal:")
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

