# UPDATED capture_assets.py
# explicit imports to debug the issue
try:
    import pyscreeze
    import PIL

    print(f"DEBUG: pyscreeze imported successfully: {pyscreeze}")
    print(f"DEBUG: PIL imported successfully: {PIL}")
except ImportError as e:
    print(f"CRITICAL ERROR importing dependencies: {e}")
    raise

import pyautogui
import time
import os
import sys


def capture_asset(name, delay=5):
    print(f"\n--- PREPARING TO CAPTURE '{name}' ---")
    print("1. Switch to your LinkedIn window NOW.")
    print(f"2. Hover your mouse over the center of the '{name}'.")
    print("3. Keep the mouse still.")

    for i in range(delay, 0, -1):
        print(f"Capturing in {i}...", end="\r")
        time.sleep(1)
    print(" " * 30, end="\r")

    # Get current mouse position
    x, y = pyautogui.position()
    print(f"Captured at mouse position: ({x}, {y})")

    # Define a small region around the mouse to capture
    width = 120
    height = 60

    # Calculate top-left corner
    left = int(x - width // 2)
    top = int(y - height // 2)

    # Take screenshot
    try:
        # On macOS Retina, screenshots might capture at 2x resolution
        # But region usually expects logical coordinates.
        screenshot = pyautogui.screenshot(region=(left, top, width, height))

        # Ensure directory exists
        os.makedirs('assets', exist_ok=True)

        filename = f"assets/{name}.png"
        screenshot.save(filename)
        print(f"SUCCESS: Saved {filename}")
        print("Please check the image file to verify it looks correct.")
        return filename
    except Exception as e:
        print(f"Screenshot failed: {e}")
        return None


def main():
    print("Welcome to the Asset Capture Utility (Debug Mode).")
    print("Navigate to LinkedIn in your browser before continuing.")

    while True:
        choice = input("\\nWhat would you like to capture? (connect/send/custom/quit): ").strip().lower()

        if choice == 'quit':
            break
        elif choice == 'connect':
            capture_asset('connect_button')
        elif choice == 'send':
            capture_asset('send_button')
        elif choice == 'custom':
            name = input("Enter a name for this asset (e.g., 'dismiss_button'): ").strip()
            capture_asset(name)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
