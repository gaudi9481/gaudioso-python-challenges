def find_max(numbers):
    if not numbers:
        raise ValueError("The list is empty. Cannot find a maximum value.")

    current_max = numbers[0]
    max_index = 0

    for i in range(1, len(numbers)):
        if numbers[i] > current_max:
            current_max = numbers[i]
            max_index = i

    return current_max, 

# Test Example with given numbers
my_numbers = [4, 18, 27, 10, 29, 27, 26]
result = find_max(my_numbers)

print(f"The maximum value in my list is: {result}")


# Using While loop instead of For
def find_max(numbers):
    if not numbers:
        raise ValueError("The list is empty. Cannot find a maximum value.")

    current_max = numbers[0]
    max_index = 0
    i = 1

    while i < len(numbers):
        if numbers[i] > current_max:
            current_max = numbers[i]
            max_index = i
        i += 1

    return current_max,  max_index

# Test Example with given numbers
my_numbers = [4, 18, 27, 10, 29, 27, 26]
result = find_max(my_numbers)

# Handle the result
if result:
    max_value, index = result
    print(f"The max value in my list is: {max_value}")
    print(f"The index of the max value is: {index}")

else:
    print("The list is empty.")


