import dataclasses
from enum import StrEnum

from ..Data.ResourceNames import ResourceNames
from ..Data.Item import ItemNames


class CropNames(StrEnum):
    Hay = "Hay"
    Bush = "Bush"
    InfectedBush = "InfectedBush"
    Tree = "Tree"
    Carrot = "Carrot"
    Pumpkin = "Pumpkin"
    Sunflower = "Sunflower"
    Cactus = "Cactus"
    Dinosaur = "Dinosaur"
    Maze = "Maze"
    # -- DLC -- #
    Rice = "rice"
    Bamboo = "bamboo"
    Coal = "coal"
    Iron = "iron"
    Quartz = "quartz"
    Block = "block"
    Mushroom = "mushroom"
    Dynamite = "dynamite"


@dataclasses.dataclass
class Crop:
    name: CropNames
    '''Name of the crop'''
    tier: int
    '''How many are you expected to obtain? 1=1B 2=100M 3=100K'''
    cost: list[ResourceNames]
    '''The Resource that it costs to plant'''
    result: ResourceNames | None
    '''The Resource gained by harvesting'''
    item: ItemNames | None = None
    '''The ItemName that unlocks planting this crop'''
    starting_crop: bool = False
    '''Is this resource available without items?'''
    used_for_cost: bool = True
    '''Can the results of this crop be used as a cost?'''
    randomized_cost: bool = True
    '''Should the costs be randomized?'''
    is_dlc: bool = False
    '''Is this from the DLC?'''
