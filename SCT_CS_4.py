# Simple Input Logger (Safe Alternative)

log_file = "keystroke_log.txt"

print("=== Keyboard Input Logger ===")
print("Type 'exit' to stop.\n")

with open(log_file, "a") as file:
    while True:
        text = input("Enter text: ")

        if text.lower() == "exit":
            print("Logging stopped.")
            break

        file.write(text + "\n")
        print("Saved!")

print(f"\nAll inputs have been stored in {log_file}")
