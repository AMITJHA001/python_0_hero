numbers = [10, 5, 20, 8, 20, 15]


def largestNum(numbers):
    largest = float('-inf')
    secondlargest = float('-inf')
    for  number in numbers:
            if number > largest:
                secondlargest = largest
                largest = number
            if number > secondlargest and number < largest:
                secondlargest = number

    return { largest: largest, secondlargest:secondlargest }



print(largestNum(numbers))


