import time
from datetime import timedelta
def mydec(inner):
    def wrapper(*args):
        start = time.time()        
        inner(*args)
        end = time.time()
        exe_time = timedelta(seconds=end-start)
        print(f"excution time:{exe_time}")
    return wrapper


def mydec1(inner):
    def wrapper(*args):    
        start = time.perf_counter()
        inner(*args)
        end = time.perf_counter()
        execution_time = start-end
        print(f"excution time:{execution_time}")
    return wrapper
    
@mydec
@mydec1
def addfunc(a,b):
    return a+b

print(addfunc(1,2))
