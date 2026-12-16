import time
def mydec(inner):
    def wrapper(*args):
        start = time.time()        
        inner(*args)
        end = time.time()
        print(f"excution time:{end-start}")
    return wrapper

@mydec
def addfunc(a,b):
    return a+b

print(addfunc(1,2))
