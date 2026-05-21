import time
import pyperclip
import pyautogui

last_clipboard = ""

while True:
    try:
        current_clipboard = pyperclip.paste()

        # Detect new clipboard content
        if current_clipboard != last_clipboard and current_clipboard != "":
            print("Clipboard changed:", current_clipboard)

            # Switch window using Alt+Tab
            pyautogui.hotkey('alt', 'tab')

            # Save current clipboard
            last_clipboard = current_clipboard

        time.sleep(0.5)

    except KeyboardInterrupt:
        print("Stopped")
        break