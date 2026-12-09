numbers = [1, 2, 3, 5, 6, 8, 10]

reslut = []
next_number = None
for number in numbers:
    if next_number:
        if number != next_number:
            reslut.append(next_number)
    next_number = number+1

print(reslut)
