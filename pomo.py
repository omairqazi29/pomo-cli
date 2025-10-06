#!/usr/bin/env python3
import time
import sys
import argparse
from datetime import datetime


def clear_line():
    """Clear the current line."""
    sys.stdout.write('\r')
    sys.stdout.write('\033[K')
    sys.stdout.flush()


def format_time(seconds):
    """Format seconds as MM:SS."""
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins:02d}:{secs:02d}"


def draw_progress_bar(current, total, width=30):
    """Draw a progress bar."""
    percentage = current / total if total > 0 else 0
    filled = int(width * percentage)
    bar = '█' * filled + '░' * (width - filled)
    return f"[{bar}] {int(percentage * 100)}%"


def play_bell():
    """Play system bell."""
    print('\a', end='', flush=True)


def run_timer(duration_minutes, label="Timer", show_progress=True):
    """Run a countdown timer."""
    total_seconds = duration_minutes * 60
    remaining = total_seconds

    print(f"\n{label} started: {duration_minutes} minutes")
    print("Press Ctrl+C to stop\n")

    try:
        while remaining > 0:
            if show_progress:
                progress = draw_progress_bar(total_seconds - remaining, total_seconds)
                time_str = format_time(remaining)
                clear_line()
                sys.stdout.write(f"{time_str} {progress}")
                sys.stdout.flush()
            else:
                clear_line()
                sys.stdout.write(f"{format_time(remaining)}")
                sys.stdout.flush()

            time.sleep(1)
            remaining -= 1

        # Timer complete
        clear_line()
        print(f"✓ {label} complete! ({duration_minutes} min)")
        play_bell()

    except KeyboardInterrupt:
        clear_line()
        elapsed = total_seconds - remaining
        print(f"\n✗ {label} stopped after {format_time(elapsed)}")
        sys.exit(0)


def run_pomodoro(work_min=25, short_break=5, long_break=15, cycles=4):
    """Run a full pomodoro session."""
    print(f"🍅 Pomodoro Timer")
    print(f"Work: {work_min}min | Short break: {short_break}min | Long break: {long_break}min")
    print(f"Cycles: {cycles}\n")

    for cycle in range(1, cycles + 1):
        print(f"\n--- Cycle {cycle}/{cycles} ---")

        # Work session
        run_timer(work_min, f"Work Session {cycle}", show_progress=True)

        # Break
        if cycle < cycles:
            run_timer(short_break, "Short Break", show_progress=False)
        else:
            print("\n🎉 All cycles complete!")
            run_timer(long_break, "Long Break", show_progress=False)

    print("\n✅ Pomodoro session finished!")


def main():
    parser = argparse.ArgumentParser(
        description='Pomodoro timer for the command line'
    )
    parser.add_argument(
        'minutes',
        type=int,
        nargs='?',
        help='Timer duration in minutes (default: start pomodoro session)'
    )
    parser.add_argument(
        '-w', '--work',
        type=int,
        default=25,
        help='Work session duration (default: 25 min)'
    )
    parser.add_argument(
        '-s', '--short',
        type=int,
        default=5,
        help='Short break duration (default: 5 min)'
    )
    parser.add_argument(
        '-l', '--long',
        type=int,
        default=15,
        help='Long break duration (default: 15 min)'
    )
    parser.add_argument(
        '-c', '--cycles',
        type=int,
        default=4,
        help='Number of cycles (default: 4)'
    )

    args = parser.parse_args()

    if args.minutes:
        # Simple timer mode
        run_timer(args.minutes, f"{args.minutes}-minute Timer")
    else:
        # Pomodoro mode
        run_pomodoro(args.work, args.short, args.long, args.cycles)


if __name__ == '__main__':
    main()
