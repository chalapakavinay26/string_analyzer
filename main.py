def analyze_string(text):
    vowels = set("aeiouAEIOU")
    vowel_count = 0
    consonant_count = 0
    digit_count = 0
    space_count = 0
    special_count = 0

    for ch in text:
        if ch.isalpha():
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
        elif ch.isdigit():
            digit_count += 1
        elif ch.isspace():
            space_count += 1
        else:
            special_count += 1

    return {
        "length": len(text),
        "vowels": vowel_count,
        "consonants": consonant_count,
        "digits": digit_count,
        "spaces": space_count,
        "special": special_count,
        "reversed": text[::-1],
    }


def are_anagrams(first_text, second_text):
    clean_first = sorted(ch.lower() for ch in first_text if ch.isalnum())
    clean_second = sorted(ch.lower() for ch in second_text if ch.isalnum())
    if not clean_first or not clean_second:
        return False
    return clean_first == clean_second


def show_menu():
    print("\n=== String Analyzer & Anagram Checker ===")
    print("1. Analyze a String")
    print("2. Check if Two Strings are Anagrams")
    print("3. Exit")


def run_string_tool():
    while True:
        show_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            text = input("Enter text to analyze: ")
            if not text.strip():
                print("Please enter non-empty text.\n")
                continue

            stats = analyze_string(text)
            print("\n--- String Analysis ---")
            print(f"Total Length : {stats['length']}")
            print(f"Vowels       : {stats['vowels']}")
            print(f"Consonants   : {stats['consonants']}")
            print(f"Digits       : {stats['digits']}")
            print(f"Spaces       : {stats['spaces']}")
            print(f"Special Chars: {stats['special']}")
            print(f"Reversed     : {stats['reversed']}")

        elif choice == "2":
            first = input("Enter first word or phrase: ").strip()
            second = input("Enter second word or phrase: ").strip()
            if not first or not second:
                print("Both inputs must be non-empty.\n")
                continue

            if are_anagrams(first, second):
                print(f"'{first}' and '{second}' are anagrams.\n")
            else:
                print(f"'{first}' and '{second}' are not anagrams.\n")

        elif choice == "3":
            print("Exiting String Analyzer.")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.\n")


if __name__ == "__main__":
    run_string_tool()
