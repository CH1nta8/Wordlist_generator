import itertools
import os

def get_input(prompt):
    value = input(prompt).strip()
    return value if value else None

def generate_combinations(chars):
    return sorted(set(''.join(p) for p in itertools.permutations(chars)))

def generate_number_combinations(length):
    start = 1  # 0 ** (length - 1)
    end = (10 ** length) - 1
    return [str(i).zfill(length) for i in range(start, end + 1)]

def save_to_file(filename, sections):
    with open(filename, 'w', encoding='utf-8') as file:
        for section_title, data in sections:
            file.write(f"{section_title}\n")
            file.write('\n'.join(data) + '\n')
    print(f"File saved as: {filename}")

def main():
    while True:
        letters = get_input("Enter letters (or press Enter to skip): ")
        numbers = get_input("Enter numbers (or press Enter to skip): ")
        symbols = get_input("Enter symbols (or press Enter to skip): ")
        
        combined_chars = (letters or '') + (numbers or '') + (symbols or '')
        letter_combinations = generate_combinations(combined_chars) if combined_chars else []
        
        print("Enter a specific digit length for numbers")
        num_length = get_input("(or press Enter to skip): ")
        number_combinations = generate_number_combinations(int(num_length)) if num_length else []
        
        print("Enter numbers separated by commas:")
        num_input = get_input("")
        elements = num_input.replace(",", "") if num_input else ''
        num_combinations = generate_combinations(elements) if elements else []
        
        data_sections = []
        if letter_combinations:
            data_sections.append(("Letter, Number, and Symbol Combinations:", letter_combinations))
        if number_combinations:
            data_sections.append(("\nSpecific Digit Length Number Combinations:", number_combinations))
        if num_combinations:
            data_sections.append(("\nCombinations from Entered Numbers:", num_combinations))
        
        if data_sections:
            file_count = 1
            while os.path.exists(f"wordlist_{file_count}.txt"):
                file_count += 1
            filename = f"wordlist_{file_count}.txt"
            save_to_file(filename, data_sections)
        
        cont = input("Do you want to generate another wordlist? (y/n): ")
        if cont.lower() != 'y':
            break

if __name__ == "__main__":
    main()
