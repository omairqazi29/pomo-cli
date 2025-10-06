# Pomo CLI

A simple command-line Pomodoro timer with progress bars and audio notifications.

## Usage

```bash
# Start a full Pomodoro session (default: 4 cycles of 25min work + 5min break)
python3 pomo.py

# Simple countdown timer
python3 pomo.py 15

# Custom Pomodoro settings
python3 pomo.py --work 30 --short 10 --long 20 --cycles 3
```

## Example

```bash
$ python3 pomo.py

🍅 Pomodoro Timer
Work: 25min | Short break: 5min | Long break: 15min
Cycles: 4

--- Cycle 1/4 ---

Work Session 1 started: 25 minutes
Press Ctrl+C to stop

24:58 [███████████████████░░░░░░░░░░░] 3%
```

## Features

- Full Pomodoro cycle management (work → break → repeat)
- Visual progress bars for work sessions
- Audio notification on completion (system bell)
- Customizable durations and cycle count
- Simple timer mode for quick countdowns
- Keyboard interrupt handling (Ctrl+C)

## Default Settings

- Work: 25 minutes
- Short break: 5 minutes
- Long break: 15 minutes
- Cycles: 4

## Options

- `--work`, `-w`: Work session duration
- `--short`, `-s`: Short break duration
- `--long`, `-l`: Long break duration
- `--cycles`, `-c`: Number of cycles

## Requirements

- Python 3.x
