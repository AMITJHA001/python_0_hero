def main(base_func):
    def warapper(*args):
        print("Hello")
        base_func(*args)
        print("how are you")
    return warapper

@main
def name(age, prof):
    print("my name is amit")
    print(f"my age is {age}, i work as {prof}")


name(29,"software developer")