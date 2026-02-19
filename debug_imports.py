import sys
import traceback

print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")

print("\n--- Attempting to import PIL (Pillow) ---")
try:
    import PIL
    print(f"PIL version: {PIL.__version__}")
    print("SUCCESS: PIL imported.")
except ImportError:
    traceback.print_exc()
except Exception:
    traceback.print_exc()

print("\n--- Attempting to import pyscreeze ---")
try:
    import pyscreeze
    print(f"pyscreeze version: {getattr(pyscreeze, '__version__', 'unknown')}")
    print("SUCCESS: pyscreeze imported.")
except ImportError:
    traceback.print_exc()
except Exception:
    traceback.print_exc()

print("\n--- Attempting to import pyautogui ---")
try:
    import pyautogui
    print(f"pyautogui version: {pyautogui.__version__}")
    print("SUCCESS: pyautogui imported.")
except Exception:
    traceback.print_exc()
