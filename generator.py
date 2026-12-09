def read_file(file):
    with open(file,'r') as file:
        for line in file:
            yield line



for row in read_file("./rr"):
    print(row)