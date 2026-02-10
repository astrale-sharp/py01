#! /usr/bin/python3

class Plant():
    """Plant class that can grow, age, and be displayed"""
    def __init__(self, name: str, height: int, age: int) -> None:
        """Create a plant"""
        self.name = name.capitalize()
        self.height = height
        self._age = age
        print(f"Created: {self.name} ({self.height}cm, {self._age} days)")

    def display(self):
        """print plant info"""
        print(f"{self.name}: {self.height}cm, {self._age} days old")

    def grow(self):
        """Grow the height of the plant"""
        self.height += 2

    def age(self):
        """Increase the age of the plant"""
        self._age += 1

    def get_info(self) -> (str, int, int):
        """Returns plant info"""
        return (self.name, self.height, self._age)


def len(lst: list) -> int:
    i = 0
    for _ in lst:
        i += 1
    return i


def main():
    print("=== Plant Factory Output ===")
    plants = [
        Plant("Rose", 50, 10),
        Plant("Cacti", 20, 10),
        Plant("Violette", 50, 15),
        Plant("Sunflower", 10, 10),
        Plant("Suneater", 99999, 99999),
    ]
    print(f"Total plants created : {len(plants)}")
    _ = plants


if __name__ == "__main__":
    main()
