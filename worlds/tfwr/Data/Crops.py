from .ResourceNames import ResourceNames
from .Item import ItemNames
from ..model.Crop import Crop, CropNames

ALL_CROPS: list[Crop] = [
    Crop(CropNames.Hay, 1, [], ResourceNames.Hay, starting_crop=True, randomized_cost=False),
    Crop(CropNames.Bush, 1, [], ResourceNames.Wood, randomized_cost=False),
    Crop(CropNames.InfectedBush, 0, [], ResourceNames.Weird_Substance, randomized_cost=False, used_for_cost=False),
    Crop(CropNames.Tree, 1, [], ResourceNames.Wood, ItemNames.Trees),
    Crop(CropNames.Carrot, 1, [ResourceNames.Wood, ResourceNames.Hay], ResourceNames.Carrot, ItemNames.Carrot),
    Crop(CropNames.Pumpkin, 2, [ResourceNames.Carrot], ResourceNames.Pumpkin, ItemNames.Pumpkins),
    Crop(CropNames.Sunflower, 0, [ResourceNames.Carrot], ResourceNames.Power, ItemNames.Sunflowers,
         used_for_cost=False),
    Crop(CropNames.Cactus, 4, [ResourceNames.Pumpkin], ResourceNames.Cactus, ItemNames.Cactus),
    Crop(CropNames.Dinosaur, 2, [ResourceNames.Cactus], ResourceNames.Bone, ItemNames.Dinosaurs),
    Crop(CropNames.Maze, 2, [ResourceNames.Weird_Substance], ResourceNames.Gold, ItemNames.Mazes, randomized_cost=False,
         used_for_cost=False),

    # -- DLC -- #
    Crop(CropNames.Rice, 3, [], ResourceNames.Rice, ItemNames.Rice, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Bamboo, 1, [], ResourceNames.Bamboo, ItemNames.Bamboo, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Coal, 4, [], ResourceNames.Coal, ItemNames.Coal, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Iron, 4, [], ResourceNames.Iron, ItemNames.Iron, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Quartz, 4, [], ResourceNames.Quartz, ItemNames.Quartz, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Block, 4, [], ResourceNames.Block, ItemNames.Mining, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Mushroom, 4, [], ResourceNames.Mushroom, ItemNames.Mushrooms, randomized_cost=False, used_for_cost=False, is_dlc=True),
    Crop(CropNames.Dynamite, 3, [], ResourceNames.Dynamite, ItemNames.Dynamite, randomized_cost=False, used_for_cost=False, is_dlc=True),
]
