def myfun():
    try:
        return "Hello"
    finally:
        return "world"


print(myfun())