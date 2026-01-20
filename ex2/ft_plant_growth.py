#! /usr/bin/python3

class Plant():
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self._age = age

    def display(self):
        print(f"{self.name}: {self.height}cm, {self._age} days old")

    def grow(self):
        self.height += 2

    def age(self):
        self._age += 1

    def get_info(self):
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
