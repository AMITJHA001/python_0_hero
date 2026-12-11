def read_line():
    with open('./sample.txt','r') as f:
        for l in f:
           yield l


line = read_line()

print(next(line))
print(next(line))
print(next(line))
print(next(line))


# for line in read_line():
#     print(line)

    
