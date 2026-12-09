
# 1. Find the sum of all elements
def find_sum(numbers):
    return sum(numbers)


# 2. Find the largest and smallest element
def find_largest_smallest(numbers):
    return max(numbers), min(numbers)


# 3. Count even and odd numbers
def count_even_odd(numbers):
    even = 0
    odd = 0

    for num in numbers:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1

    return even, odd


# 4. Search for an element
def search_element(numbers, target):
    return target in numbers


# 5. Reverse a list
def reverse_list(numbers):
    return numbers[::-1]


# 6. Remove duplicates while preserving order
def remove_duplicates(numbers):
    result = []

    for num in numbers:
        if num not in result:
            result.append(num)

    return result


# 7. Find the second-largest distinct element
def second_largest(numbers):
    unique = sorted(set(numbers))

    if len(unique) < 2:
        return None

    return unique[-2]


# 8. Separate positive and negative numbers
def separate_numbers(numbers):
    positive = []
    negative = []

    for num in numbers:
        if num > 0:
            positive.append(num)
        elif num < 0:
            negative.append(num)

    return positive, negative


# 9. Find common elements in two lists
def common_elements(list1, list2):
    result = []

    for num in list1:
        if num in list2 and num not in result:
            result.append(num)

    return result


# 10. Calculate the average
def calculate_average(numbers):
    if len(numbers) == 0:
        return None

    return sum(numbers) / len(numbers)


# 11. Count the frequency of each element
def count_frequency(numbers):
    frequency = {}

    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1

    return frequency


# 12. Check whether a list is a palindrome
def is_palindrome(numbers):
    return numbers == numbers[::-1]


# 13. Move all zeros to the end
def move_zeros(numbers):
    non_zeros = [num for num in numbers if num != 0]
    zeros = [num for num in numbers if num == 0]

    return non_zeros + zeros


# 14. Find pairs whose sum equals a target
def find_pairs(numbers, target):
    pairs = []

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pairs.append((numbers[i], numbers[j]))

    return pairs


# Testing all problems
if __name__ == "__main__":

    numbers = [10, 20, 30, 40, 50, 20, 0, -10]

    print("1. Sum:", find_sum(numbers))

    largest, smallest = find_largest_smallest(numbers)
    print("2. Largest:", largest)
    print("   Smallest:", smallest)

    even, odd = count_even_odd(numbers)
    print("3. Even:", even, "Odd:", odd)

    print("4. Search 30:", search_element(numbers, 30))
    print("5. Reversed:", reverse_list(numbers))
    print("6. Without duplicates:", remove_duplicates(numbers))
    print("7. Second largest:", second_largest(numbers))

    positive, negative = separate_numbers(numbers)
    print("8. Positive:", positive)
    print("   Negative:", negative)

    print("9. Common:", common_elements(
        [1, 2, 3, 4], [3, 4, 5, 6]
    ))

    print("10. Average:", calculate_average(numbers))
    print("11. Frequency:", count_frequency(numbers))
    print("12. Is palindrome:", is_palindrome([1, 2, 3, 2, 1]))
    print("13. Zeros at end:", move_zeros(numbers))
    print("14. Pairs:", find_pairs([2, 4, 3, 5, 7], 7))
