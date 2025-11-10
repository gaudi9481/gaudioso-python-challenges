import string

def caesar_cipher(text: str, shift: int) -> str:
    shift %= 26
    encoded_text = []
    
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            new_char_unicode = start + (ord(char) - start + shift) % 26
            new_char = chr(new_char_unicode)
            encoded_text.append(new_char)
        else:
            encoded_text.append(char)
    return "".join(encoded_text)

def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_cipher(text, -shift)

def save_to_file(filename: str, content: str):
    
    try:
        with open(filename, 'w') as f:
            f.write(content)
        print(f"Message saved successfully to {filename}")
    except IOError as e:
        print(f"Error saving file {e}")
        
if __name__ == "__main__":
    print("Caesar Cipher Encoder/Decoder")
    
    original_message = input("Enter the message to process: ")
    try:
        shift_value = int(input("Enter the shift value (an integer): "))
    except ValueError:
        print("Invalid shift value. Please enter an integer.")
        exit()
        
    encoded_message = caesar_cipher(original_message, shift_value)
    print(f"\nEncoded message: {encoded_message}")
    
    save_to_file("encoded_message.txt", encoded_message)
    
    decoded_message = caesar_decrypt(encoded_message, shift_value)
    print(f"Decoded message: {decoded_message}")  