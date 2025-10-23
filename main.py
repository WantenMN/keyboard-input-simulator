import keyboard
import time
import os

def simulate_input():
    file_path = "input.txt"
    if not os.path.exists(file_path):
        print("input.txt file not found")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    print(f"Read {len(lines)} lines of content.")
    time.sleep(1.5)  # Allow time to release keys and switch to the target input field

    for line in lines:
        line = line.rstrip("\n")
        if not line:
            continue  # Skip empty lines
        for ch in line:
            keyboard.write(ch)
        keyboard.press_and_release("enter")  # Simulate pressing Enter
        time.sleep(0.5)  # Pause 0.5 seconds between lines

def on_hotkey():
    print("Detected Ctrl+Alt+I, starting input simulation...")
    simulate_input()

# Register hotkey Ctrl+Alt+I
keyboard.add_hotkey('ctrl+alt+i', on_hotkey)

print("Script started, press Ctrl+Alt+I to trigger input. Press Ctrl+C to exit.")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\nScript exited.")