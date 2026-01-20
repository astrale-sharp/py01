

class GardenManager:
    def __init__(self, powerlevel) -> None:
        self.powerlevel = powerlevel
        self.stats = GardenStats()
        self.plants = []

    @staticmethod
    def create_garden_network():
        return GardenManager(99999999)

    @classmethod
    def from_string(cls, int_as_str):
        cls(int(int_as_str))

    def add_plant(self, plant):
        self.stats.add_plant(plant)
        self.plants += [plant]


class GardenStats:
    def __init__(self) -> None:
        self.plant = 0
        self.flowering = 0
        self.prize = 0

    def add_plant(self, plant):
        if plant.__class__ == PrizeFlower:
            self.prize += 1
        elif plant.__class__ == FloweringPlant:
            self.flowering += 1
        elif plant.__class__ == Plant:
            self.plant += 1

    def print_stat(self):
        print(f"Total plants in garden: {self.plant}")
        print(f"Flowering plants in garden {self.flowering}")
        print(f"PrizeFlower plants in garden {self.prize}")


class Plant:
    def __init__(self, name, height, age) -> None:
        self.name = name
        self.age = age
        self.height = height

    def base_desc(self):
        return f"{self.name} ({self.__class__.__name__}): "\
            f"({self.height}cm, {self.age} days)"

    def print_desc(self):
        print(self.base_desc())


class FloweringPlant(Plant):
    pass


class PrizeFlower(FloweringPlant):
    pass
