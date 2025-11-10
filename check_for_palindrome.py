import re

def is_palindrome(input_value):
    original_string = str(input_value)
    normalized_string = re.sub(r'[^a-z0-9]', '', original_string, flags=re.IGNORECASE).lower()
    reversed_string = normalized_string[::-1]
    
    if normalized_string == reversed_string:
        return f"'{original_string}' is a palindrome!"
    else:
        return f"'{original_string}' is not a palindrome."
    
word = "Madam"
print(is_palindrome(word))

phrase = "Step on no pets"
print(is_palindrome(phrase))

word2 = "Goodbye"
print(is_palindrome(word2))

number = 48266284
print(is_palindrome(number))

