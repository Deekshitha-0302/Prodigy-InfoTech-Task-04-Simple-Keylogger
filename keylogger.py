def start_keylogger():
    print("\n===== Simple Keylogger (Educational Demo) =====")
    print("This program logs only the text you type here.")
    print("Type 'EXIT' to stop logging.\n")

    entries = []

    while True:
        text = input("Type something: ")

        # Ignore empty input
        if text.strip() == "":
            print("Empty input ignored.")
            continue

        if text == "EXIT":
            break

        entries.append(text)

    with open("keystrokes.txt", "w") as file:
        for item in entries:
            file.write(item + "\n")

    print("\nKeystrokes saved successfully!")
    print("Saved as: keystrokes.txt")
    print(f"Total entries logged: {len(entries)}")


def main():
    while True:
        print("\n========== SIMPLE KEYLOGGER ==========")
        print("1. Start Logging")
        print("2. Exit")

        choice = input("Enter your choice (1/2): ")

        if choice == "1":
            start_keylogger()

        elif choice == "2":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please enter 1 or 2.")


if __name__ == "__main__":
    main()