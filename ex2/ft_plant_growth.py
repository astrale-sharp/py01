#! /usr/bin/python3

class Plant():
    """Plant class that can grow, age, and be displayed"""
    def __init__(self, name: str, height: int, age: int) -> None:
        """Create a plant"""
        self.name = name.capitalize()
        self.height = height
        self._age = age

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


rose = Plant("Rose", 50, 10)


def main():
    print("=== DAY 1 ===")
    rose.display()
    height = rose.height
    for k in range(7):
        rose.age()
        rose.grow()
    print("=== DAY 7 ===")
    print(f"Growth this week: +{height}cm")


if __name__ == "__main__":
    main()
