import dataclasses
from enum import StrEnum

from BaseClasses import ItemClassification


class ItemNames(StrEnum):
    """Upgrades in game. Used as items."""
    Loop = "Loop"
    Drone_Speed = "Drone Speed"
    Hats = "Hats"
    Grass = "Grass"
    Expand = "Expand"
    Plant = "Plant"
    """Plant anything. Also gives bushes."""
    Carrot = "Carrot"
    Watering = "Watering"
    Cactus = "Cactus"
    Fertilizer = "Fertilizer"
    Sunflowers = "Sunflowers"
    Mazes = "Mazes"
    """Unlocks or expands the max maze size"""
    TopHat = "Top Hat"
    Trees = "Trees"
    Pumpkins = "Pumpkins"
    Polyculture = "Polyculture"
    Dinosaurs = "Dinosaurs"
    Megafarm = "Megafarm"
    """Drones"""
    TheFarmersRemains = "TheFarmersRemains"
    Debug = "Debug"
    MoreDebug = "More Debug"
    Timing = "Timing"
    Simulation = "Simulation"
    Operators = "Operators"
    Senses = "Senses"
    Variables = "Variables"
    Functions = "Functions"
    Import = "Import"
    Utilities = "Utilities"
    Lists = "Lists"
    Dictionaries = "Dictionaries"
    Costs = "Costs"
    Unlock = "Unlock"
    PowerFlip = "PowerFlip"
    Teleport = "Teleport"

    Rickroll = "Rick Roll Trap"
    FreeHay = "Free Hay"


@dataclasses.dataclass
class ItemData:
    id: int
    name: ItemNames
    count: int = 1
    classification: ItemClassification = ItemClassification.progression
    secondary_count: int = 0
    secondary_classification: ItemClassification = ItemClassification.filler
