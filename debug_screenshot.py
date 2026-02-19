import pyautogui
import sys

print(f"Platform: {sys.platform}")
screen_size = pyautogui.size()
print(f"Logical Screen Size (pyautogui.size()): {screen_size}")

try:
    screenshot = pyautogui.screenshot()
    print(f"Actual Screenshot Size: {screenshot.size}")

    scale_x = screenshot.width / screen_size.width
    scale_y = screenshot.height / screen_size.height

    print(f"Calculated Scale Factor: X={scale_x}, Y={scale_y}")

    if scale_x > 1:
        print("\n--- RETINA DISPLAY DETECTED ---")
        print("You are likely on a Retina display.")
        print("Coordinates found in screenshots need to be divided by 2 to match screen coordinates.")
    else:
        print("\nStandard display detected (1x scale).")

except Exception as e:
    print(f"Error taking screenshot: {e}")
