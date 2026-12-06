"""Reminder App — by Shabd Vyas."""
import sys, time

def remind(message, minutes):
    print(f"Reminder set: '{message}' in {minutes} minute(s).")
    time.sleep(minutes * 60)
    print(f"\a REMINDER: {message}")

if __name__ == "__main__":
    if len(sys.argv) >= 3:
        remind(" ".join(sys.argv[2:]), float(sys.argv[1]))
    else:
        print("Usage: python reminder.py <minutes> <message>")
