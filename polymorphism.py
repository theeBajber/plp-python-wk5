class Car:
    def move(self):
        print("Car is driving 🚗")


class Plane:
    def move(self):
        print("Plane is flying ✈️")


class Dog:
    def move(self):
        print("Dog is running 🐕")


if __name__ == "__main__":
    vehicles = [Car(), Plane(), Dog()]

    for v in vehicles:
        v.move()

