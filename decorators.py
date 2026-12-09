def my_decorators(func):

    def wrap():
        print("before function excution")

        func()

        print("After function excution")

    return wrap



@my_decorators
def greet():
    print("hello")



greet()