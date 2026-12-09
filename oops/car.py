class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(f"{self.brand} is starting")

    def stop(self):
        print(f"{self.brand} is stopping")

car1 = Car("BMW","Black")

print(car1.color)
print(car1.brand)


car1.start()
car1.stop()
