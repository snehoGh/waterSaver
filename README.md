# WaterSaver Terminal Reminder
A command-line tool written in Python and Bash that locks your terminal at set intervals and forces you to solve a math problem before returning your command prompt

## The Problem
I often get focused on my work and forget to stay hydrated. Current notifications are too easy to reflexively ignore. This tool provides a hard cognitive block that ensures I physically drink water and calculate a math puzzle before I can regain control of my terminal.

## How It Works
1. A background shell script tracks the time elapsed since your last hydration break.
2. Once the interval passes, it triggers a Python puzzle script directly in your terminal session.
3. The script locks your command prompt, generates a random arithmetic problem, and loops until you enter the correct solution.
4. Upon success, it logs a timestamp to a local CSV file and releases your shell prompt.

![System Diagram](SystemDiagramGuide.drawio.png)

## Tech Stack
* **Languages:** Python, Bash
* **Python Libraries:** `csv`, `random`, `datetime` (Python standard library)
* **External Tools & Storage:** Unix `sleep`, local CSV log (`/tmp/water_log.csv`)

## Setup 
1. Clone the repository:
   ```bash
   git clone https://github.com/snehoGh/waterSaver
   cd waterSaver
   ```
2. Make both the Python lock script and the Bash daemon script executable
  ```bash
  chmod +x water_lock.py water_daemon.sh
  ```

## Usage
Test the math puzzle lock manually in your terminal
```bash
python3 water_lock.py
```
Example input and output:
Drink some water! Solve this to unlock your terminal:
12 + 7 = 15
Try again.
12 + 7 = 19
Unlocked!

Start the background daemon loop to trigger locks automatically on a timer
```bash
./water_daemon.sh
```
View the timestamps after each solved prompt 
```bash
cat /tmp/water_log.csv
```

## Roadmap
- [x] Add customizable difficulty settings (`easy`, `medium`, `hard`)
- [ ] Build a weekly statistics command to view hydration streaks
- [ ] Cross-platform desktop notifications

## Demo
[waterSaver Demo Walkthrough](https://app.screencastify.com/watch/kbnEKo2ohBpykcnknwwr)

## Author
Sneho Ghosh, https://github.com/snehoGh
