import dataclasses
from enum import StrEnum

from ..Data.ResourceNames import ResourceNames
from ..Data.RuleNames import RuleNames
from ..Data.Item import ItemNames
from .Requirement import Requirement

class RegionNames(StrEnum):
    Start = "Start"
    Crop = "Crop"
    Flip = "Flip"
    Hay = "Hay"
    Wood = "Wood"
    Carrot = "Carrot"
    Sunflower = "Sunflower"
    Cactus = "Cactus"
    WeirdSubstance = "WeirdSubstance"
    Maze = "Maze"
    Pumpkins = "Pumpkins"
    Drones = "Drones"
    Dinos = "Dinos"
    Grass = "GrassSanity"
    UnlockShop = "Unlock Shop"
    Bamboo = "Bamboo"
    Rice = "Rice"
    Dynamite = "Dynamite"
    Coal = "Coal"
    Iron = "Iron"
    Quartz = "Quartz"
    Block = "Block"
    Mushroom = "Mushroom"


@dataclasses.dataclass
class RegionData:
    name: RegionNames
    parent: RegionNames | None = None
    requirements: list[ItemNames | RuleNames | Requirement] | None = None
    '''A list of ItemNames, RuleNames, or Requirement objects'''

    resource: ResourceNames | None = None
    '''Resource produced by this region'''

    entrance_name: str = ""

    is_dlc: bool = False

    def __post_init__(self):
        if self.parent is not None:
            self.entrance_name = f"{self.parent} -> {self.name}"