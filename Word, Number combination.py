import itertools
import os

def get_input(prompt):
    value = input(prompt).strip()
    return value if value else None

def generate_combinations(chars):
    return set(''.join(p) for p in itertools.permutations(chars))

def generate_number_combinations(length):
    start = 1 #0 ** (length - 1)
    end = (10 ** length) - 1
    return [str(i).zfill(length) for i in range(start, end + 1)]

def save_to_file(filename, data):
    with open(filename, 'w', encoding='utf-8') as file:
        file.write('\n'.join(data))
    print(f"File saved as: {filename}")

def main():
    while True:
        letters = get_input("Enter letters (or press Enter to skip): ")
        numbers = get_input("Enter numbers (or press Enter to skip): ")
        symbols = get_input("Enter symbols (or press Enter to skip): ")
        num_length = get_input("Enter a specific digit length for numbers (or press Enter to skip): ")
        
        elements = (letters or '') + (numbers or '') + (symbols or '')
        
        all_combinations = generate_combinations(elements) if elements else []
        number_combinations = generate_number_combinations(int(num_length)) if num_length else []
        
        data = list(all_combinations) + list(number_combinations)
        
        if data:
            file_count = 1
            while os.path.exists(f"wordlist_{file_count}.txt"):
                file_count += 1
            filename = f"wordlist_{file_count}.txt"
            save_to_file(filename, data)
        
        cont = input("Do you want to generate another wordlist? (y/n): ")
        if cont.lower() != 'y':
            break

if __name__ == "__main__":
    main()
