numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]


result = dict()
for number in numbers:
    if number not in result:
        result[number] = number


print(result)

