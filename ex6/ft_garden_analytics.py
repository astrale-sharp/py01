class GardenManager:
    """Garden Manager class"""
    def __init__(self, powerlevel) -> None:
        """Creates a garden manager"""
        self.powerlevel = powerlevel
        self.plants = {}

    @staticmethod
    def create_garden_network(manager, owner):
        """Creates a garden handled by manager belonging to owner"""
        manager.plants[owner] = Garden(owner)
        print(f"Created {owner}'s garden")

    @classmethod
    def from_string(cls, int_as_str):
        """Creates a garden manager with power level set by parameter"""
        cls(int(int_as_str))

    def add_plant(self, owner, plant):
        """Adds plant to owner's garden"""
        if not self.plants[owner]:
            print("Tried to add plant to non exitent garden")
            return
        self.plants[owner].add_plant(plant)

    def print_full_stats(self):
        """Prints stats"""
        plant = 0
        flowering = 0
        prize = 0
        score = 0
        length = 0
        for owner in self.plants:
            garden = self.plants[owner]
            garden.stats.print_stat(owner)
            plant += garden.stats.plant
            flowering += garden.stats.flowering
            prize += garden.stats.prize
            length += 1
            score += garden.stats.score
        total = plant + flowering + prize
        print()
        print("=== Manager Report ===")
        print(f"Total plants: {total}")
        print(f"Regular plants: {plant}")
        print(f"Flowering plants: {flowering}")
        print(f"PrizeFlower plants: {prize}")
        print(f"Total score: {score}")
        print(f"Garden managed: {length}")


class Garden:
    """Garden class"""
    def __init__(self, name) -> None:
        """Creates a garden"""
        self.name = name
        self.plants = []
        self.stats = GardenStats()

    def add_plant(self, plant):
        """Adds plant to garden"""
        self.plants += [plant]
        self.stats.add_plant(plant)


class GardenStats:
    """Helper class to manage stats"""
    def __init__(self) -> None:
        """Creates GardenStats"""
        self.plant = 0
        self.flowering = 0
        self.prize = 0
        self.score = 0

    def add_plant(self, plant):
        """Record an add_plant operation"""
        if plant.__class__ == PrizeFlower:
            self.prize += 1
            self.score += plant.prize
        elif plant.__class__ == FloweringPlant:
            self.flowering += 1
        elif plant.__class__ == Plant:
            self.plant += 1

    def print_stat(self, owner):
        """Prints recorded stats"""
        print(f"=== {owner}'s Garden Report ===")
        total = self.plant + self.flowering + self.prize
        print(f"Total plants in {owner}'s garden: {total}")
        print(f"Regular plants in {owner}'s garden: {self.plant}")
        print(f"Flowering plants in {owner}'s garden {self.flowering}")
        print(f"PrizeFlower plants in {owner}'s garden {self.prize}")
        print(f"{owner} score: {self.score}")
        print()


class Plant:
    """Plant class"""
    def __init__(self, name, height) -> None:
        """Creates plant"""
        self.name = name
        self.height = height

    def base_desc(self):
        """Returns a base description of the plant"""
        return f"{self.name} ({self.__class__.__name__}): "\
            f"({self.height}cm"

    def print_desc(self):
        """Prints description"""
        print(self.base_desc())

    def grow(self):
        """Grows the plant"""
        self.height += 1
        return 1


class FloweringPlant(Plant):
    def __init__(self, name, height, is_blooming) -> None:
        super().__init__(name, height)
        self.is_blooming = is_blooming

    def base_desc(self):
        toret = super().base_desc()
        toret += "(blooming)" if self.is_blooming else "(yet to bloom)"
        return toret


class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, is_blooming, prize) -> None:
        super().__init__(name, height, is_blooming)
        self.prize = prize

    def base_desc(self):
        return super().base_desc() + f", Prize points: {self.prize}"


def main():
    manager = GardenManager(999999)
    GardenManager.create_garden_network(manager, "Lisa")
    GardenManager.create_garden_network(manager, "Romane")
    manager.add_plant("Lisa", Plant("Oak Tree", 121))
    manager.add_plant("Lisa", FloweringPlant("Rose", 12, True))
    manager.add_plant("Lisa", PrizeFlower("Violet", 10, False, 150))
    manager.add_plant("Lisa", PrizeFlower("Purple", 10, False, 1))
    manager.add_plant("Romane", PrizeFlower("Barabaros", 10, False, 99999999))
    manager.print_full_stats()


if __name__ == "__main__":
    main()
