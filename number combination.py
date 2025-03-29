from itertools import permutations

def generate_combinations():
    num = input("Enter numbers separated by commas: ")
    digits = num.replace(",", "")  # Remove commas
    unique_combinations = set("".join(p) for p in permutations(digits, len(digits)))
    
    for combination in sorted(unique_combinations):
        print(combination)

if __name__ == "__main__":
    generate_combinations()
