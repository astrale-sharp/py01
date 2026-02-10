class Plant:
    """Plant class"""
    def __init__(self, name, height, age) -> None:
        """Creates a plant"""
        self.name = name
        self.age = age
        self.height = height

    def base_desc(self) -> str:
        """Returns a base description of the plant"""
        return f"{self.name} ({self.__class__.__name__}): "\
            f"({self.height}cm, {self.age} days)"

    def print_desc(self):
        """Prints plant description"""


class Flower(Plant):
    def __init__(self, name, height, age, color) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        """Prints blooming status"""
        print(f"{self.name} is blooming sadly...")

    def print_desc(self):
        print(super().base_desc() + f", {self.color} color")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        """Prints shade produced by tree"""
        print(f"{self.name} provides {self.trunk_diameter * 0.34}"
              "square meters of shade...")

    def print_desc(self):
        print(super().base_desc() + f", {self.trunk_diameter}cm diameter")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_info(self):
        print(f"{self.name} is rich in {self.nutritional_value}")

    def print_desc(self):
        print(super().base_desc() + f", {self.harvest_season} harvest")


def main():
    print("=== Garden Plant Types ===")
    lst = [
        Flower("Rose", 15, 15, "red"),
        Flower("Violet", 10, 10, "blue"),
        Tree("Oak", 10, 105, 71),
        Tree("SadOak", 10, 1, 71),
        Vegetable("Tomato", 10, 1, "Summer", "iron"),
        Vegetable("SadTomato", 10, 1, "Summer", "pain"),
    ]

    for k in lst:
        k.print_desc()
        if k.__class__ == Flower:
            k.bloom()
        if k.__class__ == Tree:
            k.produce_shade()
        if k.__class__ == Vegetable:
            k.get_info()
        print()


if __name__ == "__main__":
    main()
