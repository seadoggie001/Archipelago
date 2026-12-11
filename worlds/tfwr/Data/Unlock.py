from ..model.UnlockData import UnlockData, UnlockCost
from .ResourceNames import ResourceNames

# Do not modify this file, instead, update the script. See: tfwr/scritps/GetUnlockDetails.py

ALL_UNLOCKS:list[UnlockData] = [
    UnlockData(
        name="Utilities_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 1000),
        ],
        parent_unlock="functions",
    ),
    UnlockData(
        name="Dinosaurs_0",
        cost=[
            UnlockCost(ResourceNames.Cactus, 2000),
        ],
        parent_unlock="cactus",
    ),
    UnlockData(
        name="Dinosaurs_1",
        cost=[
            UnlockCost(ResourceNames.Cactus, 12000),
        ],
        parent_unlock="cactus",
    ),
    UnlockData(
        name="Dinosaurs_2",
        cost=[
            UnlockCost(ResourceNames.Cactus, 24000),
        ],
        parent_unlock="cactus",
    ),
    UnlockData(
        name="Dinosaurs_3",
        cost=[
            UnlockCost(ResourceNames.Cactus, 48000),
        ],
        parent_unlock="cactus",
    ),
    UnlockData(
        name="Dinosaurs_4",
        cost=[
            UnlockCost(ResourceNames.Cactus, 96000),
        ],
        parent_unlock="cactus",
    ),
    UnlockData(
        name="Dinosaurs_5",
        cost=[
            UnlockCost(ResourceNames.Cactus, 192000),
        ],
        parent_unlock="cactus",
    ),
    UnlockData(
        name="Carrots_0",
        cost=[
            UnlockCost(ResourceNames.Wood, 50),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_1",
        cost=[
            UnlockCost(ResourceNames.Wood, 250),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_2",
        cost=[
            UnlockCost(ResourceNames.Wood, 500),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_3",
        cost=[
            UnlockCost(ResourceNames.Wood, 1000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_4",
        cost=[
            UnlockCost(ResourceNames.Wood, 2000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_5",
        cost=[
            UnlockCost(ResourceNames.Wood, 4000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_6",
        cost=[
            UnlockCost(ResourceNames.Wood, 8000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_7",
        cost=[
            UnlockCost(ResourceNames.Wood, 16000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_8",
        cost=[
            UnlockCost(ResourceNames.Wood, 32000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Carrots_9",
        cost=[
            UnlockCost(ResourceNames.Wood, 64000),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Polyculture_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 3000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Polyculture_1",
        cost=[
            UnlockCost(ResourceNames.Bone, 10000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Polyculture_2",
        cost=[
            UnlockCost(ResourceNames.Bone, 20000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Polyculture_3",
        cost=[
            UnlockCost(ResourceNames.Bone, 40000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Polyculture_4",
        cost=[
            UnlockCost(ResourceNames.Bone, 80000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Debug_2_0",
        cost=[
            UnlockCost(ResourceNames.Gold, 500),
        ],
        parent_unlock="debug",
    ),
    UnlockData(
        name="Mining_0",
        cost=[
            UnlockCost(ResourceNames.Carrot, 20),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_1",
        cost=[
            UnlockCost(ResourceNames.Block, 50),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_2",
        cost=[
            UnlockCost(ResourceNames.Rice, 60),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_3",
        cost=[
            UnlockCost(ResourceNames.Coal, 30),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_4",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 200),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_5",
        cost=[
            UnlockCost(ResourceNames.Iron, 70),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_6",
        cost=[
            UnlockCost(ResourceNames.Quartz, 90),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Mining_7",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 250),
        ],
        parent_unlock="expand",
        is_dlc=True,
    ),
    UnlockData(
        name="Debug_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 50),
            UnlockCost(ResourceNames.Wood, 50),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Special_Soils_0",
        cost=[
            UnlockCost(ResourceNames.Rice, 800),
            UnlockCost(ResourceNames.Bamboo, 1000),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_0",
        cost=[
            UnlockCost(ResourceNames.Rice, 50),
            UnlockCost(ResourceNames.Iron, 5),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_1",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 1000),
            UnlockCost(ResourceNames.Iron, 10),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_2",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 30000),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_3",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 60000),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_4",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 120000),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_5",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 240000),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Petrified_Pumpkins_6",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 480000),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Treasure_Map_0",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 40000),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Treasure_Map_1",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 200),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Treasure_Map_2",
        cost=[
            UnlockCost(ResourceNames.Quartz, 40),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Treasure_Map_3",
        cost=[
            UnlockCost(ResourceNames.Quartz, 80),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Treasure_Map_4",
        cost=[
            UnlockCost(ResourceNames.Quartz, 160),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Operators_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 150),
            UnlockCost(ResourceNames.Wood, 10),
        ],
        parent_unlock="plant",
    ),
    UnlockData(
        name="Explosive_Drill_0",
        cost=[
            UnlockCost(ResourceNames.Dynamite, 12000000),
            UnlockCost(ResourceNames.Mushroom, 120000),
        ],
        parent_unlock="dynamite",
        is_dlc=True,
    ),
    UnlockData(
        name="Megafarm_0",
        cost=[
            UnlockCost(ResourceNames.Gold, 2000),
        ],
        parent_unlock="mazes",
    ),
    UnlockData(
        name="Megafarm_1",
        cost=[
            UnlockCost(ResourceNames.Gold, 8000),
        ],
        parent_unlock="mazes",
    ),
    UnlockData(
        name="Megafarm_2",
        cost=[
            UnlockCost(ResourceNames.Gold, 16000),
        ],
        parent_unlock="mazes",
    ),
    UnlockData(
        name="Megafarm_3",
        cost=[
            UnlockCost(ResourceNames.Gold, 32000),
        ],
        parent_unlock="mazes",
    ),
    UnlockData(
        name="Megafarm_4",
        cost=[
            UnlockCost(ResourceNames.Gold, 64000),
        ],
        parent_unlock="mazes",
    ),
    UnlockData(
        name="Rice_0",
        cost=[
            UnlockCost(ResourceNames.Coal, 10),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_1",
        cost=[
            UnlockCost(ResourceNames.Block, 100),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_2",
        cost=[
            UnlockCost(ResourceNames.Block, 500),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_3",
        cost=[
            UnlockCost(ResourceNames.Block, 1000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_4",
        cost=[
            UnlockCost(ResourceNames.Block, 2000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_5",
        cost=[
            UnlockCost(ResourceNames.Block, 4000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_6",
        cost=[
            UnlockCost(ResourceNames.Block, 8000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Rice_7",
        cost=[
            UnlockCost(ResourceNames.Block, 16000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Senses_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 100),
        ],
        parent_unlock="operators",
    ),
    UnlockData(
        name="Debug_Place_0",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 1200),
        ],
        parent_unlock="bamboo",
        is_dlc=True,
    ),
    UnlockData(
        name="Underground_Leaderboard_0",
        cost=[
            UnlockCost(ResourceNames.Dynamite, 20000),
            UnlockCost(ResourceNames.Bamboo, 200000),
        ],
        parent_unlock="dynamite",
        is_dlc=True,
    ),
    UnlockData(
        name="Loops_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 5),
        ],
    ),
    UnlockData(
        name="Mushrooms_0",
        cost=[
            UnlockCost(ResourceNames.Quartz, 60),
            UnlockCost(ResourceNames.Pumpkin, 100),
        ],
        parent_unlock="quartz",
        is_dlc=True,
    ),
    UnlockData(
        name="Mushrooms_1",
        cost=[
            UnlockCost(ResourceNames.Gold, 600),
        ],
        parent_unlock="quartz",
        is_dlc=True,
    ),
    UnlockData(
        name="Mushrooms_2",
        cost=[
            UnlockCost(ResourceNames.Gold, 1200),
        ],
        parent_unlock="quartz",
        is_dlc=True,
    ),
    UnlockData(
        name="Mushrooms_3",
        cost=[
            UnlockCost(ResourceNames.Gold, 2400),
        ],
        parent_unlock="quartz",
        is_dlc=True,
    ),
    UnlockData(
        name="Mushrooms_4",
        cost=[
            UnlockCost(ResourceNames.Gold, 4800),
        ],
        parent_unlock="quartz",
        is_dlc=True,
    ),
    UnlockData(
        name="Grass_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 100),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_1",
        cost=[
            UnlockCost(ResourceNames.Hay, 300),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_2",
        cost=[
            UnlockCost(ResourceNames.Wood, 500),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_3",
        cost=[
            UnlockCost(ResourceNames.Wood, 1000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_4",
        cost=[
            UnlockCost(ResourceNames.Wood, 2000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_5",
        cost=[
            UnlockCost(ResourceNames.Wood, 4000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_6",
        cost=[
            UnlockCost(ResourceNames.Wood, 8000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_7",
        cost=[
            UnlockCost(ResourceNames.Wood, 16000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_8",
        cost=[
            UnlockCost(ResourceNames.Wood, 32000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Grass_9",
        cost=[
            UnlockCost(ResourceNames.Wood, 64000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Jump_0",
        cost=[
            UnlockCost(ResourceNames.Iron, 5),
            UnlockCost(ResourceNames.Coal, 30),
        ],
        parent_unlock="coal",
        is_dlc=True,
    ),
    UnlockData(
        name="Watering_0",
        cost=[
            UnlockCost(ResourceNames.Wood, 50),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_1",
        cost=[
            UnlockCost(ResourceNames.Wood, 200),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_2",
        cost=[
            UnlockCost(ResourceNames.Wood, 400),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_3",
        cost=[
            UnlockCost(ResourceNames.Wood, 800),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_4",
        cost=[
            UnlockCost(ResourceNames.Wood, 1600),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_5",
        cost=[
            UnlockCost(ResourceNames.Wood, 3200),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_6",
        cost=[
            UnlockCost(ResourceNames.Wood, 6400),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_7",
        cost=[
            UnlockCost(ResourceNames.Wood, 12800),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Watering_8",
        cost=[
            UnlockCost(ResourceNames.Wood, 25600),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Hats_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 50),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Underground_Senses_0",
        cost=[
            UnlockCost(ResourceNames.Block, 50),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Functions_0",
        cost=[
            UnlockCost(ResourceNames.Carrot, 40),
        ],
        parent_unlock="variables",
    ),
    UnlockData(
        name="Quartz_0",
        cost=[
            UnlockCost(ResourceNames.Iron, 50),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Quartz_1",
        cost=[
            UnlockCost(ResourceNames.Iron, 200),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Quartz_2",
        cost=[
            UnlockCost(ResourceNames.Iron, 400),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Quartz_3",
        cost=[
            UnlockCost(ResourceNames.Iron, 800),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Costs_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 2500),
        ],
        parent_unlock="dictionaries",
    ),
    UnlockData(
        name="Expand_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 30),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_1",
        cost=[
            UnlockCost(ResourceNames.Wood, 20),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_2",
        cost=[
            UnlockCost(ResourceNames.Wood, 30),
            UnlockCost(ResourceNames.Carrot, 20),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_3",
        cost=[
            UnlockCost(ResourceNames.Wood, 100),
            UnlockCost(ResourceNames.Carrot, 50),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_4",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 1000),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_5",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 2000),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_6",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 4000),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_7",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 8000),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Expand_8",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 16000),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Top_Hat_0",
        cost=[
            UnlockCost(ResourceNames.Gold, 100000000),
            UnlockCost(ResourceNames.Cactus, 1000000000),
            UnlockCost(ResourceNames.Hay, 1000000000),
            UnlockCost(ResourceNames.Carrot, 1000000000),
            UnlockCost(ResourceNames.Wood, 10000000000),
        ],
        parent_unlock="mazes",
    ),
    UnlockData(
        name="Cactus_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 5000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Cactus_1",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 20000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Cactus_2",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 40000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Cactus_3",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 80000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Cactus_4",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 160000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Cactus_5",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 320000),
        ],
        parent_unlock="pumpkins",
    ),
    UnlockData(
        name="Pyramid_0",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 10000),
        ],
        parent_unlock="bamboo",
        is_dlc=True,
    ),
    UnlockData(
        name="Pyramid_1",
        cost=[
            UnlockCost(ResourceNames.Gold, 400),
        ],
        parent_unlock="bamboo",
        is_dlc=True,
    ),
    UnlockData(
        name="Pyramid_2",
        cost=[
            UnlockCost(ResourceNames.Gold, 800),
        ],
        parent_unlock="bamboo",
        is_dlc=True,
    ),
    UnlockData(
        name="Pyramid_3",
        cost=[
            UnlockCost(ResourceNames.Gold, 1600),
        ],
        parent_unlock="bamboo",
        is_dlc=True,
    ),
    UnlockData(
        name="Pyramid_4",
        cost=[
            UnlockCost(ResourceNames.Gold, 3200),
        ],
        parent_unlock="bamboo",
        is_dlc=True,
    ),
    UnlockData(
        name="Variables_0",
        cost=[
            UnlockCost(ResourceNames.Carrot, 35),
        ],
        parent_unlock="operators",
    ),
    UnlockData(
        name="Iron_0",
        cost=[
            UnlockCost(ResourceNames.Block, 90),
        ],
        parent_unlock="coal",
        is_dlc=True,
    ),
    UnlockData(
        name="Iron_1",
        cost=[
            UnlockCost(ResourceNames.Coal, 50),
        ],
        parent_unlock="coal",
        is_dlc=True,
    ),
    UnlockData(
        name="Iron_2",
        cost=[
            UnlockCost(ResourceNames.Coal, 150),
        ],
        parent_unlock="coal",
        is_dlc=True,
    ),
    UnlockData(
        name="Iron_3",
        cost=[
            UnlockCost(ResourceNames.Coal, 450),
        ],
        parent_unlock="coal",
        is_dlc=True,
    ),
    UnlockData(
        name="Iron_4",
        cost=[
            UnlockCost(ResourceNames.Bamboo, 10000000),
        ],
        parent_unlock="coal",
        is_dlc=True,
    ),
    UnlockData(
        name="Trees_0",
        cost=[
            UnlockCost(ResourceNames.Wood, 50),
            UnlockCost(ResourceNames.Carrot, 70),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_1",
        cost=[
            UnlockCost(ResourceNames.Hay, 300),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_2",
        cost=[
            UnlockCost(ResourceNames.Hay, 600),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_3",
        cost=[
            UnlockCost(ResourceNames.Hay, 1200),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_4",
        cost=[
            UnlockCost(ResourceNames.Hay, 2400),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_5",
        cost=[
            UnlockCost(ResourceNames.Hay, 4800),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_6",
        cost=[
            UnlockCost(ResourceNames.Hay, 9600),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_7",
        cost=[
            UnlockCost(ResourceNames.Hay, 19200),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_8",
        cost=[
            UnlockCost(ResourceNames.Hay, 38400),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Trees_9",
        cost=[
            UnlockCost(ResourceNames.Hay, 76800),
        ],
        parent_unlock="carrots",
    ),
    UnlockData(
        name="Auto_Unlock_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 5000),
        ],
        parent_unlock="costs",
    ),
    UnlockData(
        name="Fertilizer_0",
        cost=[
            UnlockCost(ResourceNames.Wood, 500),
        ],
        parent_unlock="watering",
    ),
    UnlockData(
        name="Fertilizer_1",
        cost=[
            UnlockCost(ResourceNames.Wood, 1500),
        ],
        parent_unlock="watering",
    ),
    UnlockData(
        name="Fertilizer_2",
        cost=[
            UnlockCost(ResourceNames.Wood, 3000),
        ],
        parent_unlock="watering",
    ),
    UnlockData(
        name="Fertilizer_3",
        cost=[
            UnlockCost(ResourceNames.Wood, 6000),
        ],
        parent_unlock="watering",
    ),
    UnlockData(
        name="The_Farmers_Remains_0",
        cost=[
            UnlockCost(ResourceNames.Bone, 100000000),
        ],
        parent_unlock="dinosaurs",
    ),
    UnlockData(
        name="Bamboo_0",
        cost=[
            UnlockCost(ResourceNames.Rice, 50),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_1",
        cost=[
            UnlockCost(ResourceNames.Rice, 400),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_2",
        cost=[
            UnlockCost(ResourceNames.Rice, 800),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_3",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 100),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_4",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 200),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_5",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 400),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_6",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 800),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Bamboo_7",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 1600),
        ],
        parent_unlock="rice",
        is_dlc=True,
    ),
    UnlockData(
        name="Pumpkins_0",
        cost=[
            UnlockCost(ResourceNames.Wood, 500),
            UnlockCost(ResourceNames.Carrot, 200),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_1",
        cost=[
            UnlockCost(ResourceNames.Carrot, 1000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_2",
        cost=[
            UnlockCost(ResourceNames.Carrot, 2000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_3",
        cost=[
            UnlockCost(ResourceNames.Carrot, 4000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_4",
        cost=[
            UnlockCost(ResourceNames.Carrot, 8000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_5",
        cost=[
            UnlockCost(ResourceNames.Carrot, 16000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_6",
        cost=[
            UnlockCost(ResourceNames.Carrot, 32000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_7",
        cost=[
            UnlockCost(ResourceNames.Carrot, 64000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_8",
        cost=[
            UnlockCost(ResourceNames.Carrot, 128000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Pumpkins_9",
        cost=[
            UnlockCost(ResourceNames.Carrot, 256000),
        ],
        parent_unlock="trees",
    ),
    UnlockData(
        name="Mazes_0",
        cost=[
            UnlockCost(ResourceNames.Weird_Substance, 1000),
        ],
        parent_unlock="fertilizer",
    ),
    UnlockData(
        name="Mazes_1",
        cost=[
            UnlockCost(ResourceNames.Cactus, 12000),
        ],
        parent_unlock="fertilizer",
    ),
    UnlockData(
        name="Mazes_2",
        cost=[
            UnlockCost(ResourceNames.Cactus, 24000),
        ],
        parent_unlock="fertilizer",
    ),
    UnlockData(
        name="Mazes_3",
        cost=[
            UnlockCost(ResourceNames.Cactus, 48000),
        ],
        parent_unlock="fertilizer",
    ),
    UnlockData(
        name="Mazes_4",
        cost=[
            UnlockCost(ResourceNames.Cactus, 96000),
        ],
        parent_unlock="fertilizer",
    ),
    UnlockData(
        name="Mazes_5",
        cost=[
            UnlockCost(ResourceNames.Cactus, 192000),
        ],
        parent_unlock="fertilizer",
    ),
    UnlockData(
        name="Import_0",
        cost=[
            UnlockCost(ResourceNames.Carrot, 80),
        ],
        parent_unlock="functions",
    ),
    UnlockData(
        name="Coal_0",
        cost=[
            UnlockCost(ResourceNames.Block, 20),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Coal_1",
        cost=[
            UnlockCost(ResourceNames.Rice, 150),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Coal_2",
        cost=[
            UnlockCost(ResourceNames.Rice, 1000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Coal_3",
        cost=[
            UnlockCost(ResourceNames.Rice, 2000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Coal_4",
        cost=[
            UnlockCost(ResourceNames.Rice, 4000),
        ],
        parent_unlock="mining",
        is_dlc=True,
    ),
    UnlockData(
        name="Lists_0",
        cost=[
            UnlockCost(ResourceNames.Carrot, 500),
        ],
        parent_unlock="variables",
    ),
    UnlockData(
        name="Simulation_0",
        cost=[
            UnlockCost(ResourceNames.Gold, 5000),
        ],
        parent_unlock="timing",
    ),
    UnlockData(
        name="Plant_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 50),
        ],
        parent_unlock="speed",
    ),
    UnlockData(
        name="Ore_Boost_0",
        cost=[
            UnlockCost(ResourceNames.Coal, 200),
            UnlockCost(ResourceNames.Iron, 100),
            UnlockCost(ResourceNames.Quartz, 20),
        ],
        parent_unlock="quartz",
        is_dlc=True,
    ),
    UnlockData(
        name="Prospecting_0",
        cost=[
            UnlockCost(ResourceNames.Coal, 32),
        ],
        parent_unlock="iron",
        is_dlc=True,
    ),
    UnlockData(
        name="Speed_0",
        cost=[
            UnlockCost(ResourceNames.Hay, 20),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Speed_1",
        cost=[
            UnlockCost(ResourceNames.Wood, 20),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Speed_2",
        cost=[
            UnlockCost(ResourceNames.Wood, 50),
            UnlockCost(ResourceNames.Carrot, 50),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Speed_3",
        cost=[
            UnlockCost(ResourceNames.Carrot, 500),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Speed_4",
        cost=[
            UnlockCost(ResourceNames.Carrot, 1000),
        ],
        parent_unlock="loops",
    ),
    UnlockData(
        name="Leaderboard_0",
        cost=[
            UnlockCost(ResourceNames.Gold, 1000000),
            UnlockCost(ResourceNames.Bone, 2000000),
        ],
        parent_unlock="simulation",
    ),
    UnlockData(
        name="Dictionaries_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 2500),
        ],
        parent_unlock="lists",
    ),
    UnlockData(
        name="Timing_0",
        cost=[
            UnlockCost(ResourceNames.Pumpkin, 1000),
        ],
        parent_unlock="debug",
    ),
    UnlockData(
        name="Dynamite_0",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 80),
            UnlockCost(ResourceNames.Gold, 4000),
        ],
        parent_unlock="mushrooms",
        is_dlc=True,
    ),
    UnlockData(
        name="Dynamite_1",
        cost=[
            UnlockCost(ResourceNames.Mushroom, 400),
        ],
        parent_unlock="mushrooms",
        is_dlc=True,
    ),
    UnlockData(
        name="Dynamite_2",
        cost=[
            UnlockCost(ResourceNames.Quartz, 50),
        ],
        parent_unlock="mushrooms",
        is_dlc=True,
    ),
    UnlockData(
        name="Dynamite_3",
        cost=[
            UnlockCost(ResourceNames.Quartz, 100),
        ],
        parent_unlock="mushrooms",
        is_dlc=True,
    ),
    UnlockData(
        name="Dynamite_4",
        cost=[
            UnlockCost(ResourceNames.Quartz, 200),
        ],
        parent_unlock="mushrooms",
        is_dlc=True,
    ),
    UnlockData(
        name="Sunflowers_0",
        cost=[
            UnlockCost(ResourceNames.Carrot, 500),
        ],
        parent_unlock="watering",
    ),
]