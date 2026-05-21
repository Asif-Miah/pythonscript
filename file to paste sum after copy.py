import time
import re
import pyperclip
import pyautogui
import keyboard

last_clipboard = ""
last_switch_time = 0

print("Running...")
print("CTRL+C → switch tab")
print("Multiple numbers → SUM copied")
print("F8 → stop\n")

while True:
    try:
        # Stop
        if keyboard.is_pressed('f8'):
            print("Stopped")
            break

        current_clipboard = pyperclip.paste().strip()

        # New copied data
        if current_clipboard and current_clipboard != last_clipboard:

            last_clipboard = current_clipboard

            print("\nCopied Data:")
            print(current_clipboard)

            # Extract numbers
            numbers = re.findall(r'-?\d+(?:,\d+)*(?:\.\d+)?', current_clipboard)
            numbers = [n.replace(',', '') for n in numbers]

            # If multiple numbers → sum them
            if len(numbers) >= 2:

                total = sum(float(n) for n in numbers)

                if total.is_integer():
                    total = int(total)

                print("SUM =", total)

                # Copy SUM only
                pyperclip.copy(str(total))

            # ALWAYS switch tab
            if time.time() - last_switch_time > 0.8:
                pyautogui.hotkey('alt', 'tab')
                last_switch_time = time.time()

                print("Switched tab")

        time.sleep(0.15)

    except KeyboardInterrupt:
        break