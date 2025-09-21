import itertools
import string

def generate_combinations(max_length=3, output_file="combinations.txt"):
    """
    Generate all English character combinations up to max_length.
    Saves results to a file.
    """
    letters = string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'

    with open(output_file, "w") as f:
        for length in range(1, max_length + 1):
            for combo in itertools.product(letters, repeat=length):
                f.write("".join(combo) + "\n")

    print(f"[✔] Combinations up to length {max_length} saved in {output_file}")

if __name__ == "__main__":
    # change max_length to whatever you want
    generate_combinations(max_length=3)
