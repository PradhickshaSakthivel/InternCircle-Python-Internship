import subprocess
import sys

while True:
    print("\n===== INTERN CIRCLE PROJECT 2 =====")
    print("1. Play Number Guessing Game")
    print("2. Count Words in a File")
    print("3. Quit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        subprocess.run([sys.executable, "number_guessing.py"])

    elif choice == "2":
        subprocess.run([sys.executable, "word_counter.py"])

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")