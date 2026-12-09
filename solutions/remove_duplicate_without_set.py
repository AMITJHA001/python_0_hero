numbers = [1, 2, 2, 3, 4, 4, 5, 5, 6]

def remove_deuplicate(numbers):
    result = []
    for number in numbers:
        if number not in result:
            result.append(number)
    return result

print(remove_deuplicate(numbers))


