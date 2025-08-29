# Smartphone Class Example with Inheritance & Encapsulation

class Smartphone:
    def __init__(self, brand, model, storage):
        # attributes
        self.brand = brand
        self.model = model
        self._storage = storage   # protected attribute (encapsulation)

    def make_call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")

    def take_photo(self):
        print(f"📸 Taking a photo with {self.brand} {self.model}...")

    def get_storage(self):
        return f"Storage: {self._storage}GB"

# Inheritance Example
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # inherit from Smartphone
        self.gpu = gpu

    def play_game(self, game):
        print(f"🎮 Playing {game} with {self.gpu} GPU on {self.brand} {self.model}!")


# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 14", 128)
    phone1.make_call("0712345678")
    print(phone1.get_storage())

    phone2 = GamingPhone("Asus", "ROG Phone 7", 256, "Adreno 740")
    phone2.play_game("PUBG Mobile")
