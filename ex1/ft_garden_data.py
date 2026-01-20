#! /usr/bin/python3

class Plant():
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.age = age

    def display(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


rose = Plant("Rose", 50, 10)
cacti = Plant("Cacti", 20, 10)
violette = Plant("Violette", 50, 15)


def main():
    print("=== Garden Plant Registry ===")
    rose.display()
    cacti.display()
    violette.display()


if __name__ == "__main__":
    main()
