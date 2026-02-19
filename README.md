# LinkedIn Network Helper 🤝

A simple Python tool to help you grow your professional network efficiently.
It automates the repetitive clicking of "Connect" buttons, allowing you to focus on meaningful interactions.

**Designed for:** Expanding your network through existing connections (Friends of Friends).

## 🌟 Features

*   **Human-Friendly**: Uses random pauses (8-15s) just like a real person.
*   **Daily Safety Limits**: Stops automatically after 15 requests to keep your account safe.
*   **Smart Navigation**: Finds "Connect" buttons and automatically moves to Page 2, 3, etc.
*   **Cross-Platform**: Works on Mac (including Retina displays) and Windows.

---

## 🛠️ Getting Started (For Non-Coders)

You don't need to be an expert! Just follow these steps.

### 1. Install a Code Editor
We recommend downloading **[VS Code](https://code.visualstudio.com/)** or **[PyCharm Community](https://www.jetbrains.com/pycharm/download/)**. They are free and easy to use.

### 2. Install Python
Download and install **[Python](https://www.python.org/downloads/)** (Version 3.10 or newer).
*   *Windows users*: Make sure to check the box **"Add Python to PATH"** during installation.

### 3. Setup the Project
1.  Download this folder.
2.  Open the folder in VS Code or PyCharm.
3.  Open the "Terminal" (usually at the bottom of the screen) and type:
    ```bash
    pip install -r requirements.txt
    ```

---

## 📸 Important: Teaching the Script

Since every computer screen is different, you need to show the script what the buttons look like on *your* screen.

1.  Create a folder named `assets` inside the project folder.
2.  Use your computer's "Snipping Tool" or "Screenshot" feature to take small pictures of the following items:
    *   **`connect_button.png`**: The "Connect" button.
    *   **`send_button.png`**: The "Send" button in the popup (or "Send without note").
    *   **`page_2.png`**, **`page_3.png`**, etc.: The small page numbers at the bottom of the search results.

**Tip**: Crop existing screenshots tightly around the text. Save them as `.png` files in the `assets` folder.

---

## 🚀 How to Use

**The Strategy: "Friends of Friends"**
1.  Go to a connection's profile on LinkedIn.
2.  Click on their **"Connections"** (e.g., "500+ connections").
3.  Filter by "2nd" degree connections (people who know your friends).
4.  Run the script!

**Running the Script:**
1.  In your terminal, type:
    ```bash
    python main.py
    ```
2.  **Immediately switch back to your LinkedIn browser window.**
3.  Watch it work! It will click "Connect", send the request, wait a random amount of time, and repeat.

**Stopping the Script:**
*   To stop immediately, move your mouse quickly to the top-left corner of the screen.
*   Or press `Ctrl+C` in the terminal window.

---

## ⚙️ Customization

You can change the settings in `main.py` if you want to be faster or slower:

```python
DAILY_LIMIT = 15        # How many requests before stopping
DELAY_MIN = 8           # Minimum seconds to wait
DELAY_MAX = 15          # Maximum seconds to wait
```

## ⚠️ Disclaimer

**Educational Use Only.** Automating actions on websites can violate Terms of Service. This tool includes safety features (random delays, limits), but use it responsibly and at your own risk.
