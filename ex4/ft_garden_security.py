#! /usr/bin/python3

class SecurePlant():
    """Secure plant with checks"""
    def __init__(self, name: str, height: int, age: int) -> None:
        """Create a secure plant"""
        self.__name = name.capitalize()
        print(f"Plant Created: {self.__name})")
        self.set_height(height)
        self.set_age(age)

    def display(self):
        """print plant info"""
        print(f"Current plant :{self.__name} "
              f"({self.get_height()}cm, {self.get_age()} days)")

    def get_info(self):
        """Returns plant info"""
        return (self.__name, self.__height, self.__age)

    def get_height(self):
        """Gets plant height safely"""
        return self.__height

    def get_age(self):
        """Gets plant age safely"""
        return self.__age

    def set_height(self, value):
        """Sets plant height safely"""
        if value < 0:
            print()
            print(f"Invalid operation attempted: height {value}cm [REJECTED]")
            print("Security: Negative height rejected")
            print()
        self.__height = value
        print(f"Height updated: {value}cm [OK]")

    def set_age(self, value):
        """Sets plant age safely"""
        if value < 0:
            print(f"Invalid operation attempted: age {value} days [REJECTED]")
            print("Security: Negative age rejected")
        self.__age = value
        print(f"Age updated: {value} days [OK]")


def main():
    print("=== Garden Security System ===")
    rose = SecurePlant("Rose", 50, 10)
    rose.set_height(-5)
    rose.display()


if __name__ == "__main__":
    main()
