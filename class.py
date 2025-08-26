class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self):
        print(f"Calling with {self.model}...")

    def take_photo(self):
        print(f"Taking a photo with {self.model}...")

    def __str__(self):
        return f"Smartphone: {self.model}, Brand: {self.brand}, Storage: {self.storage}GB"


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self):
        print(f"Playing a game on {self.model} with {self.gpu} GPU!")


if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 15", 256)
    print(phone1)
    phone1.take_photo()
    phone1.call()

    phone2 = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")
    print(phone2)
    phone2.play_game()

