import pyautogui
import cv2
import time
import random
import os
import sys

# Configuration
DAILY_LIMIT = 15
DELAY_MIN = 8  # Decreased from 20
DELAY_MAX = 15  # Decreased from 30
CONFIDENCE_THRESHOLD = 0.8
DRY_RUN = False  # Set to True to test detection without clicking


def get_scale_factor():
    """
    Calculate the screen scale factor (Retina vs Standard).
    - macOS Retina: Screenshots are often 2x the logical screen size.
    - Windows: Usually 1.0, but pyautogui handles DPI differently depending on settings.
    This function ensures mouse coordinates match the visual screen.
    """
    try:
        screen_width = pyautogui.size().width
        screenshot_width = pyautogui.screenshot().width
        scale = screenshot_width / screen_width
        if scale > 1:
            print(f"High-DPI Display detected (Scale: {scale}). Adjusting coordinates...")
        return scale
    except Exception:
        return 1.0


# Calculate scale once at startup
SCALE_FACTOR = get_scale_factor()


def random_sleep():
    """Sleep for a random duration between DELAY_MIN and DELAY_MAX."""
    duration = random.uniform(DELAY_MIN, DELAY_MAX)
    print(f"Sleeping for {duration:.2f} seconds...")
    time.sleep(duration)


def find_and_click(image_name, region=None):
    """
    Find an image on screen and click it.
    Returns True if found and clicked, False otherwise.
    """
    image_path = os.path.join('assets', image_name)
    if not os.path.exists(image_path):
        print(f"Error: Asset '{image_name}' not found at {image_path}")
        return False

    try:
        # locateOnScreen returns coordinates in screenshot pixels (Physical)
        location = pyautogui.locateOnScreen(image_path, confidence=CONFIDENCE_THRESHOLD, region=region)
        if location:
            # We must divide by scale factor to get logical coordinates for moveTo
            center_x, center_y = pyautogui.center(location)

            target_x = center_x / SCALE_FACTOR
            target_y = center_y / SCALE_FACTOR

            print(f"Found {image_name} at ({center_x}, {center_y}) [Physical] -> ({target_x}, {target_y}) [Logical]")

            if not DRY_RUN:
                # Add some human-like movement?
                pyautogui.moveTo(target_x, target_y, duration=random.uniform(0.5, 1.0))
                pyautogui.click()
            else:
                pyautogui.moveTo(target_x, target_y, duration=random.uniform(0.5, 1.0))
                print(f"[DRY RUN] Would click {image_name}")

            return True
        else:
            return False
    except pyautogui.ImageNotFoundException:
        return False
    except Exception as e:
        print(f"Error searching for {image_name}: {e}")
        return False


def main():
    print(f"Starting LinkedIn Automation...")
    print(f"Daily Limit: {DAILY_LIMIT}")
    print(f"Delay Range: {DELAY_MIN}-{DELAY_MAX}s")

    if not os.path.exists('assets'):
        print("Error: 'assets' directory not found. Please run capture_assets.py first.")
        return

    count = 0
    fail_count = 0

    try:
        while count < DAILY_LIMIT:
            print(f"\\n--- Attempt {count + 1}/{DAILY_LIMIT} ---")

            # 1. Look for 'Connect' button
            if find_and_click('connect_button.png'):
                print("Clicked 'Connect'. Waiting for modal...")
                time.sleep(random.uniform(1.5, 2.5))

                # 2. Look for 'Send' or 'Send without note'
                # You might need to capture both variants
                if find_and_click('send_button.png'):
                    print("Clicked 'Send'. Request sent!")
                    count += 1
                    fail_count = 0  # Reset fail count on success
                    random_sleep()
                    continue
                else:
                    print("Could not find 'Send' button. Closing modal manually or retrying...")
                    # Optional: Look for a close button or press ESC
                    pyautogui.press('numLock')  # Dummy key or ESC to close if stuck?
                    # pyautogui.press('esc')

            # If we didn't find connect or send, scroll down to find more
            print("No actionable buttons found. Scrolling...")
            pyautogui.scroll(-500)  # Scroll down
            time.sleep(random.uniform(2, 4))

            fail_count += 1

            # Pagination Logic: If we've scrolled a few times without success, look for page numbers
            if fail_count >= 3:
                print("Checking for pagination (Page 2 - Page 5)...")
                page_clicked = False
                # Check for pages 2, 3, 4, 5 in order
                for page_num in range(2, 6):
                    if find_and_click(f'page_{page_num}.png'):
                        print(f"Found Page {page_num} button. Navigating...")
                        fail_count = 0  # Reset fail count
                        time.sleep(5)  # Wait for page load
                        page_clicked = True
                        break

                if page_clicked:
                    continue

            if fail_count > 10:
                print("Too many failures in a row (and no pagination found). Stopping to avoid issues.")
                break

    except pyautogui.FailSafeException:
        print("\nFail-safe triggered from mouse corner. Stopping script.")
    except KeyboardInterrupt:
        print("\nAutomation stopped by user.")

    print(f"\nFinished. Total requests sent: {count}")


if __name__ == "__main__":
    main()
