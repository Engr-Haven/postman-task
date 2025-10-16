class Pet:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Species: {self.species}, Age: {self.age}")
        print("=========================================================")
        print(
            f"Happy Birthday to {self.name}! You are now {self.age + 1} years old!")


dog = Pet("Rover", "Dog", 3)
dog.display_info()
