import string
from collections import Counter


# Function to count words from a text file
def count_words(path):

    try:
        # Open file safely
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return None

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split text into words
    words = text.split()

    # Count word frequency
    word_counts = Counter(words)

    return word_counts


# Main Word Counter Program
def main():

    print("===== WORD COUNTER =====")

    file_path = input("Enter text file name: ")

    counts = count_words(file_path)

    if counts is not None:

        # Total number of words
        total_words = sum(counts.values())

        # Unique words
        unique_words = len(counts)

        print("\n===== WORD COUNT RESULTS =====")
        print("Total words:", total_words)
        print("Unique words:", unique_words)

        # Display top 10 common words
        print("\n===== TOP 10 COMMON WORDS =====")
        print(f"{'Word':<15}{'Count':>5}")
        print("-" * 20)

        for word, count in counts.most_common(10):
            print(f"{word:<15}{count:>5}")


# Program execution starts here
if __name__ == "__main__":
    main()
