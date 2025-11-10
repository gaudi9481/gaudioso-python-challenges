import math

def is_prime(number: int) -> bool:
    if number < 2:
        return False
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True


def get_primes_up_to(limit: int) -> list[int]:
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes


def save_primes_to_file(primes: list[int], filename: str = "prime_results.txt"):
    try:
        with open(filename, 'w') as f:
            for prime in primes:
                f.write(str(prime) + '\n')
        print(f"Successfully saved {len(primes)} prime numbers to {filename}")
    except IOError as e:
        print(f"Error saving to file {filename}: {e}")


def main():
    print("It's the Prime Number Checker!")
    all_found_primes = set()

    while True:
        user_input = input("Enter a number to check or 'q' to quit: ")

        if user_input.lower() == 'q':
            break

        try:
            limit = int(user_input)
            if limit < 2:
                print("Please enter a number greater than 1.")
                continue

            primes_list = get_primes_up_to(limit)
            all_found_primes.update(primes_list)
            print(f"Prime numbers up to {limit}: {primes_list}")

            is_input_prime = is_prime(limit)
            print(f"The number {limit} {'is' if is_input_prime else 'is not'} prime.")

        except ValueError:
            print("Invalid input. Please enter an integer or 'q'.")

    if all_found_primes:
        sorted_primes = sorted(all_found_primes)
        save_primes_to_file(sorted_primes)

    print("Thanks for checking out thw Prime Number Checker!")


if __name__ == "__main__":
    main()
