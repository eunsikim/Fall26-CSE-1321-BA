class Dog:
    # This is a CLASS attribute
    # This attribute and value belongs
    # to the Dog Class, not to a Dog Object
    dog_counter = 0

    def __init__(self, name):
        # This is a OBJECT/INSTANCE attribute
        # It belongs to an object
        self.name = name

        Dog.dog_counter += 1


def main():
    print(f"Dog Counter: {Dog.dog_counter}")
    d1 = Dog("Fido")
    print(f"Dog Counter: {Dog.dog_counter}")
    d2 = Dog("Doe")
    print(f"Dog Counter: {Dog.dog_counter}")
    d3 = Dog("Test")

    print(d1.name)
    print(d2.name)
    print(f"Dog Counter: {Dog.dog_counter}")


if __name__ == "__main__":
    main()