import time
import pyperclip
import pyautogui
import keyboard

last_clipboard = ""
waiting_for_paste = False
paste_detected = False

print("Running...")
print("Copy text -> auto switch window")
print("After paste, it returns back.")

while True:
    try:
        current_clipboard = pyperclip.paste()

        # Detect new clipboard content
        if current_clipboard != last_clipboard and current_clipboard != "":
            last_clipboard = current_clipboard

            print("Copied:", current_clipboard)

            # Switch window
            pyautogui.hotkey('alt', 'tab')

            waiting_for_paste = True
            paste_detected = False

            # avoid immediate trigger
            time.sleep(0.5)

        # Detect paste
        if waiting_for_paste:

            ctrl_pressed = keyboard.is_pressed('ctrl')
            v_pressed = keyboard.is_pressed('v')

            if ctrl_pressed and v_pressed and not paste_detected:
                paste_detected = True

                print("Paste detected")

                # wait for paste to finish
                time.sleep(0.5)

                # return to previous window
                pyautogui.hotkey('alt', 'tab')

                waiting_for_paste = False

                # cooldown
                time.sleep(1)

        time.sleep(0.05)

    except KeyboardInterrupt:
        print("Stopped")
        break