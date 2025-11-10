import string

# Code using string slicing as first approach
def reverse_string(input_string):
    return input_string[::-1]

original_string = "Challenge Accepted"
reversed_result = reverse_string(original_string)

print(reversed_result)

# Second version usng a for loop
def reverse_string_loop(input_string):
    reversed_str = "Challenge Accepted"
    for char in input_string:
        reversed_str = char + reversed_str
    return reversed_str

# Update to ignore whitespace, punctuation, make work for list or strings, and performance comparison
import string
import timeit
from typing import Any

def reverse_data(input_data, ignore_chars="") -> Any:
    
    if isinstance(input_data, str):
        translator = str.maketrans('', '', ignore_chars)
        clean_data = input_data.translate(translator)
        return clean_data[::-1]
    
    elif isinstance(input_data, list):
        clean_list = []
        if ignore_chars:
            translator = str.maketrans('', '', ignore_chars)
            for item in input_data:
                if isinstance(item, str):
                    clean_list.append(item.translate(translator))
                else:
                    clean_list.append(item)
        else:
            clean_list = input_data.copy()
        return clean_list[::-1]
    else:
        raise TypeError("Input needs to be a string or list.")

def run_tests():
    # Test examples
    test_string = "Challenge accepted and completed!"
    chars_to_ignore = string.whitespace + string.punctuation
    reversed_string = reverse_data(test_string, ignore_chars=chars_to_ignore)
    print(f"Original String: '{test_string}'")
    print(f"Reversed (Clean): '{reversed_string}'")
    print("-" * 20)

    test_list = [4, "lucky!", "number.", 8]
    reversed_list = reverse_data(test_list, ignore_chars=string.punctuation)
    print(f"Original List: {test_list}")
    print(f"Reversed (Clean): {reversed_list}")
    print("-" * 20)
# Main execution entry point
if __name__ == "__main__":
    run_tests()