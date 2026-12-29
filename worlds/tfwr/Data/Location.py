from .Unlock import ALL_UNLOCKS
from ..model.Crop import CropNames
from ..model.Requirement import Requirement
from ..model.LocationData import LocationData, Statistic, TimedStatistic
from ..Data.Item import ItemNames
from ..Data.Region import RegionNames
from ..Data.RuleNames import RuleNames
from ..Data.ResourceNames import ResourceNames


class Options:
    GrassSanity = "Grass Sanity"
    DLC = "DLC"


class UnlockNames:
    Plant = "Plant"
    Loops = "Loops"
    Hats = "Hats"
    Speed = "Speed"
    Grass = "Grass"
    Expand = "Expand"
    Carrots = "Carrots"
    Teleport = "Teleport"
    Debug = "Debug"
    Operators = "Operators"
    Watering = "Watering"
    Trees = "Trees"
    Debug2 = "Debug2"
    Timing = "Timing"
    Fertilizer = "Fertilizer"
    Sunflowers = "Sunflowers"
    Pumpkins = "Pumpkins"
    Simulation = "Simulation"
    Lists = "Lists"
    Functions = "Functions"
    Mazes = "Mazes"
    PowerFlip = "PowerFlip"
    Cactus = "Cactus"
    Polyculture = "Polyculture"
    Leaderboard = "Leaderboard"
    Dictionaries = "Dictionaries"
    Import = "Import"
    Utilities = "Utilities"
    TopHat = "TopHat"
    Megafarm = "Megafarm"
    Dinosaurs = "Dinosaurs"
    Costs = "Costs"
    TheFarmersRemains = "TheFarmersRemains"
    AutoUnlock = "AutoUnlock"


def add_grass_sanity() -> list[LocationData]:
    i: int = 23000
    locations: list[LocationData] = []
    for x in range(0, 32):
        for y in range(0, 32):
            loc = LocationData(
                i,
                name=f"Grass ({x}, {y})",
                description=f"Harvest hay at ({x}, {y})",
                region=RegionNames.Grass,
                option=Options.GrassSanity,
            )
            locations.append(add_requirements(loc, x, y))
            i += 1
    return locations


def add_requirements(loc: LocationData, x: int, y: int) -> LocationData:
    if x == 0 and y == 0:
        pass
    elif x == 0 and y < 3:
        loc.requirements = [Requirement(ItemNames.Expand)]
    elif x < 3 and y < 3:
        loc.requirements = [Requirement(ItemNames.Expand, 2)]
    elif x < 4 and y < 4:
        loc.requirements = [Requirement(ItemNames.Expand, 3)]
    elif x < 6 and y < 6:
        loc.requirements = [Requirement(ItemNames.Expand, 4)]
    elif x < 8 and y < 8:
        loc.requirements = [Requirement(ItemNames.Expand, 5)]
    elif x < 12 and y < 12:
        loc.requirements = [Requirement(ItemNames.Expand, 6)]
    elif x < 16 and y < 16:
        loc.requirements = [Requirement(ItemNames.Expand, 7)]
    elif x < 22 and y < 22:
        loc.requirements = [Requirement(ItemNames.Expand, 8)]
    else:
        loc.requirements = [Requirement(ItemNames.Expand, 9)]
    return loc


def add_all_shops() -> list[LocationData]:
    loc_id: int = 25000
    locations: list[LocationData] = []
    for unlock in ALL_UNLOCKS:
        locations.append(LocationData(
            loc_id,
            name="Unlock Shop: " + unlock.name,
            description=shop_desc,
            region=RegionNames.UnlockShop,
            requirements=[],
            unlock=unlock,
            option=Options.DLC if unlock.is_dlc else None
        ))
        loc_id += 1
    return locations


def shop_name(name: str, i: int, count: int) -> str:
    name = "Unlock Shop: " + name
    if count > 1:
        name = name + " " + str(i + 1)
    return name


shop_desc = "Unlockable item in the upgrade menu"

# Location identifiers start at 10K and are grouped by categories into their own 1K ids. "Categories" are not regions.
ALL_LOCATION_DATA: list[LocationData] = [
    # region 10Ks Not crop related
    LocationData(
        10000,
        name="Hello World!",
        description="Run your first code",
        region=RegionNames.Start,
        achievement="RUN_YOUR_FIRST_CODE"
    ),
    LocationData(
        10001,
        name="Ouroboros",
        description="Create an infinite loop",
        region=RegionNames.Start,
        achievement="INFINITE_LOOP",
        requirements=[
            Requirement(ItemNames.Loop)
        ],
    ),
    LocationData(
        10002,
        name="It's ALIVE!",
        description="Expand the farm",
        region=RegionNames.Start,
        achievement="EXPAND",
        requirements=[
            Requirement(ItemNames.Expand)
        ]
    ),
    LocationData(
        10003,
        name="Error 404 - Achievement not found",
        description="Cause a runtime error",
        region=RegionNames.Start,
        achievement="CAUSE_A_RUNTIME_ERROR"
    ),
    LocationData(
        10004,
        name="Not quite bacon...",
        description="Pet the piggy",
        region=RegionNames.Start,
        achievement="PET_THE_PIGGY"
    ),
    LocationData(
        10005,
        name="func(func(func(func(func))))",
        description="Pass a function to a function",
        region=RegionNames.Start,
        achievement="HIGHER_ORDER_PROGRAMMING",
        requirements=[
            Requirement(ItemNames.Functions)
        ]
    ),
    LocationData(
        10006,
        name="What are you doing in my swamp!?",
        description="Make the entire farm have a water level > 0.5",
        region=RegionNames.Start,
        achievement="MUD_FARM",
        requirements=[
            Requirement(ItemNames.Watering),
            Requirement(ItemNames.MoreDebug),
        ]
    ),
    LocationData(
        10007,
        name="Treasure Hunter",
        description="Solve a maze that fills the whole farm",
        region=RegionNames.Maze,
        achievement="TREASURE_HUNTER"
    ),
    LocationData(
        10008,
        name="Parallel Processing",
        description="Use multiple drones",
        region=RegionNames.Drones,
        achievement="USE_MULTIPLE_DRONES"
    ),
    LocationData(
        10009,
        name="Fashionable",
        description="Wear a hat",
        region=RegionNames.Start,
        achievement="EQUIP_A_NEW_HAT",
        requirements=[RuleNames.AnyHatItems],
    ),
    LocationData(
        10010,
        name="Ancient Lizard Hat",
        description="Equip the dinosaur hat",
        region=RegionNames.Dinos,
        achievement="EQUIP_DINO_HAT",
    ),
    LocationData(
        10011,
        name="Healer",
        description="Heal an infected plant",
        region=RegionNames.WeirdSubstance,
        achievement="HEALER",
    ),
    LocationData(
        10012,
        name="Big Farm",
        description="Reach the maximum farm size",
        region=RegionNames.Start,
        achievement="BIG_FARM",
        requirements=[
            RuleNames.ReallyBigFarm
        ],
    ),
    LocationData(
        10013,
        name="Chaos",
        description="Open 20 windows at once. You monster.",
        region=RegionNames.Start,
        achievement="CHAOS",
    ),
    LocationData(
        10014,
        name="sutcaC",
        description="Sort a full field of cactus the wrong way round",
        region=RegionNames.Cactus,
        achievement="WRONG_ORDER",
    ),
    LocationData(
        10015,
        name="Patagotitan",
        description="Have a dinosaur that fills the entire farm",
        region=RegionNames.Dinos,
        achievement="LONG_DINOSAUR",
    ),
    LocationData(
        10016,
        name="Swarm",
        description="Have 32 drones at once",
        region=RegionNames.Drones,
        achievement="SWARM",
        requirements=[
            Requirement(ItemNames.Megafarm, 5)
        ],
    ),
    LocationData(
        10017,
        name="Stack Overflow",
        description="Stack overflow. Not the website.",
        region=RegionNames.Start,
        achievement="STACK_OVERFLOW",
        requirements=[
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        10018,
        name="Circular Import",
        description="Import a file from another file that imports from...",
        region=RegionNames.Start,
        achievement="CIRCULAR_IMPORT",
        requirements=[
            Requirement(ItemNames.Import),
        ],
    ),
    LocationData(
        10019,
        name="Prize Pumpkin",
        description="Harvest a 32x32 pumpkin",
        region=RegionNames.Pumpkins,
        achievement="GIANT_PUMPKIN",
        requirements=[RuleNames.ReallyBigFarm],
    ),
    LocationData(
        10020,
        name="Size Matters",
        description="Get a dinosaur to length 1K",
        region=RegionNames.Dinos,
        achievement="SIZE_MATTERS",
        requirements=[
            Requirement(ItemNames.Expand, 9),
            Requirement(ItemNames.Dinosaurs, 4),
            Requirement(ItemNames.Drone_Speed, 5),
        ],
    ),
    LocationData(
        10021,
        name="Recycling",
        description="Reuse the same maze 300 times",
        region=RegionNames.Maze,
        achievement="RECYCLING",
        requirements=[Requirement(ItemNames.Fertilizer, 3)],
    ),
    LocationData(
        10022,
        name="Fashion Show",
        description="Equip 5 different hats on 5 drones",
        region=RegionNames.Drones,
        achievement="FASHION_SHOW",
        requirements=[
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Hats),
        ],
    ),
    LocationData(
        10023,
        name="Maze",
        description="Spawn a maze",
        region=RegionNames.Maze,
        achievement="SPAWN_MAZE",
    ),
    # endregion
    # region 11Ks Flips
    LocationData(
        11000,
        name="Acrobat",
        description="Do a flip!",
        achievement="DO_A_FLIP",
        region=RegionNames.Flip,
        statistic=Statistic(ResourceNames.Flips, "1")
    ),
    LocationData(
        11001,
        name="10 Flips",
        description="Flip 10 times",
        region=RegionNames.Flip,
        statistic=Statistic(ResourceNames.Flips, "10")
    ),
    LocationData(
        11002,
        name="Flipping Awesome",
        description="Flip 100 times",
        region=RegionNames.Flip,
        statistic=Statistic(ResourceNames.Flips, "100"),
    ),
    LocationData(
        11003,
        name="Getting Dizzy",
        description="Flip 1K times",
        region=RegionNames.Flip,
        statistic=Statistic(ResourceNames.Flips, "1K"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 2),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        11004,
        name="All the flips",
        description="Flip 10K times",
        region=RegionNames.Flip,
        statistic=Statistic(ResourceNames.Flips, "10K"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 4),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        11005,
        name="Just keep flipping, just keep flipping",
        description="Flip 100K times",
        region=RegionNames.Flip,
        statistic=Statistic(ResourceNames.Flips, "100K"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 5),
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.PowerFlip),
            Requirement(ItemNames.Sunflowers),
        ],
    ),
    # endregion
    # region 12Ks Plant one crop
    LocationData(
        12001,
        name="Bring Me a shrubbery!",
        description="Plant a bush",
        region=RegionNames.Crop,
        achievement="PLANT_BUSH",
        single_crop=CropNames.Bush,
    ),
    LocationData(
        12002,
        name="Carrots",
        description="Plant a carrot",
        region=RegionNames.Crop,
        achievement="PLANT_CARROTS",
        requirements=[
            Requirement(ItemNames.Carrot),
            RuleNames.CanTill
        ],
        single_crop=CropNames.Carrot,
    ),
    LocationData(
        12003,
        name="Pumpkins",
        description="Plant a pumpkin",
        region=RegionNames.Crop,
        achievement="PLANT_PUMPKIN",
        requirements=[
            Requirement(ItemNames.Pumpkins),
            RuleNames.CanTill
        ],
        single_crop=CropNames.Pumpkin,
    ),
    LocationData(
        12004,
        name="Sunflowers",
        description="Plant a sunflower",
        region=RegionNames.Crop,
        achievement="PLANT_SUNFLOWER",
        requirements=[
            Requirement(ItemNames.Sunflowers),
            RuleNames.CanTill
        ],
        single_crop=CropNames.Sunflower,
    ),
    LocationData(
        12005,
        name="Cactus",
        description="Plant a cactus",
        region=RegionNames.Crop,
        achievement="PLANT_CACTUS",
        requirements=[
            Requirement(ItemNames.Cactus),
            RuleNames.CanTill
        ],
        single_crop=CropNames.Cactus,
    ),
    LocationData(
        12006,
        name="Tree",
        description="Plant a tree",
        region=RegionNames.Crop,
        achievement="PLANT_TREE",
        requirements=[
            Requirement(ItemNames.Trees)
        ],
        single_crop=CropNames.Tree,
    ),
    LocationData(
        12007,
        name="Bamboo",
        description="Plant a bamboo",
        region=RegionNames.Crop,
        achievement="PLANT_BAMBOO",
        requirements=[
            Requirement(ItemNames.Bamboo)
        ],
        single_crop=CropNames.Bamboo,
    ),
    # endregion
    # region 13Ks Hay
    LocationData(
        13000,
        name="10 Hay",
        description="Farm 10 hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "10"),
    ),
    LocationData(
        13001,
        name="Hay Fever",
        description="Farm 100 hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "100"),
    ),
    LocationData(
        13002,
        name="Hey, Farmer!",
        description="Farm 1K Hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "1K"),
        requirements=[
            Requirement(ItemNames.Grass, 2),
            Requirement(ItemNames.Loop),
        ],
    ),
    LocationData(
        13003,
        name="Cause I have farmed 10K Hay",
        description="Farm 10K hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "10K"),
        requirements=[
            Requirement(ItemNames.Grass, 3),
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm),
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.Expand),
        ],
    ),
    LocationData(
        13004,
        name="Hay Master",
        description="Farm 100K hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "100K"),
        requirements=[
            Requirement(ItemNames.Grass, 4),
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 2),
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.Expand, 2),
        ],
    ),
    LocationData(
        13005,
        name="1M Hay",
        description="Farm 1M hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "1M"),
        requirements=[
            Requirement(ItemNames.Grass, 6),
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.Expand, 3),
        ],
    ),
    LocationData(
        13006,
        name="10M Hay",
        description="Farm 10M hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "10M"),
        requirements=[
            Requirement(ItemNames.Grass, 7),
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.Expand, 4),
        ],
    ),
    LocationData(
        13007,
        name="100M Hay",
        description="Farm 100M hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "100M"),
        requirements=[
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Megafarm, 4),
            Requirement(ItemNames.Grass, 8),
            Requirement(ItemNames.Expand, 4),
        ],
    ),
    LocationData(
        13008,
        name="Big Hay Farmer",
        description="Farm 1B hay",
        region=RegionNames.Hay,
        statistic=Statistic(ResourceNames.Hay, "1B"),
        requirements=[
            RuleNames.MaxedOutFarm,
            Requirement(ItemNames.Grass, 10),
        ],
    ),
    # endregion
    # region 15Ks Carrot
    LocationData(
        15000,
        name="10 carrots",
        description="Farm 10 carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "10"),
    ),
    LocationData(
        15001,
        name="Must be a bunny",
        description="Farm 100 carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "100"),
        requirements=[
            Requirement(ItemNames.Carrot, 2),
            Requirement(ItemNames.Expand),
        ]
    ),
    LocationData(
        15002,
        name="Carrot Farmer",
        description="Farm 1K carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "1K"),
        requirements=[
            Requirement(ItemNames.Carrot, 2),
            Requirement(ItemNames.Expand, 2),
        ],
    ),
    LocationData(
        15003,
        name="10K carrots",
        description="Farm 10K carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "10K"),
        requirements=[
            Requirement(ItemNames.Carrot, 4),
            Requirement(ItemNames.Expand, 4),
        ],
    ),
    LocationData(
        15004,
        name="100K Carrots",
        description="Farm 100K carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "100K"),
        requirements=[
            Requirement(ItemNames.Carrot, 5),
            Requirement(ItemNames.Expand, 5),
            Requirement(ItemNames.Megafarm),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        15005,
        name="All the carrots",
        description="Farm 1M carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "1M"),
        requirements=[
            Requirement(ItemNames.Carrot, 6),
            Requirement(ItemNames.Expand, 6),
            Requirement(ItemNames.Megafarm, 2),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        15006,
        name="10M Carrots",
        description="Farm 10M carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "10M"),
        requirements=[
            Requirement(ItemNames.Carrot, 7),
            Requirement(ItemNames.Expand, 7),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        15007,
        name="100M Carrots",
        description="Farm 100M carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "100M"),
        requirements=[
            Requirement(ItemNames.Carrot, 8),
            Requirement(ItemNames.Expand, 8),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        15008,
        name="Orange you glad you're done with carrots?",
        description="Farm 1B carrots",
        region=RegionNames.Carrot,
        statistic=Statistic(ResourceNames.Carrot, "1B"),
        requirements=[
            Requirement(ItemNames.Carrot, 10),
            Requirement(ItemNames.Expand, 9),
            Requirement(ItemNames.Megafarm, 5),
            Requirement(ItemNames.Functions),
        ],
    ),
    # endregion
    # region 16Ks Wood
    LocationData(
        16000,
        name="10 Wood",
        description="Farm 10 wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "10"),
    ),
    LocationData(
        16001,
        name="100 Wood",
        description="Farm 100 wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "100"),
    ),
    LocationData(
        16002,
        name="Deforestation",
        description="Farm 1K Wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "1K"),
        requirements=[
            Requirement(ItemNames.Expand),
            Requirement(ItemNames.Trees),
        ],
    ),
    LocationData(
        16003,
        name="10K Wood",
        description="Farm 10K Wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "10K"),
        requirements=[
            Requirement(ItemNames.Trees, 2),
            Requirement(ItemNames.Expand, 2),
            Requirement(ItemNames.Megafarm, 1),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        16004,
        name="100K Wood",
        description="Farm 100K Wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "100K"),
        requirements=[
            Requirement(ItemNames.Trees, 3),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Megafarm, 2),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        16005,
        name="1M Wood",
        description="Farm 1M Wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "1M"),
        requirements=[
            Requirement(ItemNames.Trees, 5),
            Requirement(ItemNames.Expand, 5),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        16006,
        name="10M Wood",
        description="Farm 10M Wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "10M"),
        requirements=[
            Requirement(ItemNames.Trees, 6),
            Requirement(ItemNames.Expand, 6),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        16007,
        name="100M Wood",
        description="Farm 100M Wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "100M"),
        requirements=[
            Requirement(ItemNames.Trees, 8),
            Requirement(ItemNames.Expand, 7),
            Requirement(ItemNames.Megafarm, 4),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        16008,
        name="Big Wood Farmer",
        description="Farm 1B wood",
        region=RegionNames.Wood,
        statistic=Statistic(ResourceNames.Wood, "1B"),
        requirements=[
            Requirement(ItemNames.Trees, 10),
            Requirement(ItemNames.Expand, 9),
            Requirement(ItemNames.Megafarm, 5),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        16009,
        name="Woodn't you know it, you're on the clock",
        description="Farm 1B wood in 1 minute",
        region=RegionNames.Wood,
        timed=TimedStatistic(ResourceNames.Wood, "1B", "1m"),
        requirements=[
            Requirement(ItemNames.Trees, 10),
            RuleNames.MaxedOutFarm
        ]
    ),
    # endregion
    # region 17Ks Pumpkin
    LocationData(
        17000,
        name="10 Pumpkins",
        description="Farm 10 pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "10"),
    ),
    LocationData(
        17001,
        name="Jack Collector",
        description="Farm 100 pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "100"),
    ),
    LocationData(
        17002,
        name="1K Pumpkins",
        description="Farm 1K Pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "1K"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 2),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Drone_Speed),
        ],
    ),
    LocationData(
        17003,
        name="10K Pumpkins",
        description="Farm 10K Pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "10K"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 3),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Drone_Speed),
        ],
    ),
    LocationData(
        17004,
        name="100K Pumpkins",
        description="Farm 100K Pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "100K"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 4),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Drone_Speed),
        ],
    ),
    LocationData(
        17005,
        name="1M Pumpkins",
        description="Farm 1M Pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "1M"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 5),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Drone_Speed),
        ],
    ),
    LocationData(
        17006,
        name="10M Pumpkins",
        description="Farm 10M Pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "10M"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 6),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Drone_Speed),
        ],
    ),
    LocationData(
        17007,
        name="Big Pumpkin Farmer",
        description="Farm 100M pumpkins",
        region=RegionNames.Pumpkins,
        statistic=Statistic(ResourceNames.Pumpkin, "100M"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 7),
            Requirement(ItemNames.Expand, 4),
            Requirement(ItemNames.Drone_Speed),
        ],
    ),
    LocationData(
        17008,
        name="Pumpkin Master",
        description="Farm 20M pumpkins in 1 minute",
        region=RegionNames.Pumpkins,
        timed=TimedStatistic(ResourceNames.Pumpkin, "20M", "1m"),
        requirements=[
            Requirement(ItemNames.Pumpkins, 10),
            Requirement(ItemNames.Expand, 4),
            RuleNames.MaxedOutFarm,
        ]
    ),
    # endregion
    # region 18Ks Power
    LocationData(
        18000,
        name="10 Power",
        description="Farm 10 power",
        region=RegionNames.Sunflower,
        statistic=Statistic(ResourceNames.Power, "10"),
    ),
    LocationData(
        18001,
        name="Flower Power",
        description="Farm 100 power",
        region=RegionNames.Sunflower,
        statistic=Statistic(ResourceNames.Power, "100"),
    ),
    LocationData(
        18002,
        name="Power Farmer",
        description="Farm 1K Power",
        region=RegionNames.Sunflower,
        statistic=Statistic(ResourceNames.Power, "1K"),
        requirements=[
            Requirement(ItemNames.Expand, 3),
        ],
    ),
    LocationData(
        18003,
        name="Over 9000!",
        description="Farm 9001 power",
        region=RegionNames.Sunflower,
        statistic=Statistic(ResourceNames.Power, "9001"),
        requirements=[
            Requirement(ItemNames.Expand, 4),
            Requirement(ItemNames.Drone_Speed, 2),
            Requirement(ItemNames.Megafarm, 2),
            Requirement(ItemNames.Megafarm),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        18004,
        name="Unlimited Power Farmer",
        description="Farm 100K Power",
        region=RegionNames.Sunflower,
        statistic=Statistic(ResourceNames.Power, "100K"),
        requirements=[
            Requirement(ItemNames.Expand, 5),
            Requirement(ItemNames.Drone_Speed, 3),
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        18005,
        name="Sunflower Master",
        description="Farm 12K power in 1 minute",
        region=RegionNames.Sunflower,
        timed=TimedStatistic(ResourceNames.Power, "12K", "1m"),
        requirements=[
            RuleNames.MaxedOutFarm,
        ]
    ),
    # endregion
    # region 19Ks Cacti
    LocationData(
        19000,
        name="10 Cacti",
        description="Farm 10 cacti",
        region=RegionNames.Cactus,
        statistic=Statistic(ResourceNames.Cactus, "10")
    ),
    LocationData(
        19001,
        name="A Little Pokey",
        description="Farm 100 cacti",
        region=RegionNames.Cactus,
        statistic=Statistic(ResourceNames.Cactus, "100")
    ),
    LocationData(
        19002,
        name="Can't touch this (ow!)",
        description="Farm 1K Cacti",
        region=RegionNames.Cactus,
        statistic=Statistic(ResourceNames.Cactus, "1K"),
        requirements=[
            Requirement(ItemNames.Expand, 2),
        ]
    ),
    LocationData(
        19003,
        name="10K Cacti",
        description="Farm 10K Cacti",
        region=RegionNames.Cactus,
        statistic=Statistic(ResourceNames.Cactus, "10K"),
        requirements=[
            Requirement(ItemNames.Expand, 4),
        ]
    ),
    LocationData(
        19004,
        name="Kinda Prickly",
        description="Farm 100K cacti",
        region=RegionNames.Cactus,
        statistic=Statistic(ResourceNames.Cactus, "100K"),
        requirements=[
            Requirement(ItemNames.Expand, 5),
        ]
    ),
    LocationData(
        19005,
        name="Big Cactus Farmer",
        description="Farm 1M cacti",
        region=RegionNames.Cactus,
        statistic=Statistic(ResourceNames.Cactus, "1M"),
        requirements=[
            Requirement(ItemNames.Expand, 6),
        ]
    ),
    LocationData(
        19006,
        name="Cactus Master",
        description="Farm 20M cacti in 1 minute",
        region=RegionNames.Cactus,
        timed=TimedStatistic(ResourceNames.Cactus, "20M", "1m"),
        requirements=[
            RuleNames.MaxedOutFarm
        ]
    ),
    # endregion
    # region 20Ks Gold
    LocationData(
        20000,
        name="10 Gold",
        description="Farm 10 Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "10")
    ),
    LocationData(
        20001,
        name="Golden Thumb",
        description="Farm 100 Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "100")
    ),
    LocationData(
        20002,
        name="Gold Farmer",
        description="Farm 1K Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "1K"),
        requirements=[
            Requirement(ItemNames.Senses),
            Requirement(ItemNames.Operators),
        ]
    ),
    LocationData(
        20003,
        name="Raking in the Gold",
        description="Farm 10K Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "10K"),
        requirements=[
            Requirement(ItemNames.Senses),
            Requirement(ItemNames.Operators),
        ]
    ),
    LocationData(
        20004,
        name="All that Glitters",
        description="Farm 100K Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "100K"),
        requirements=[
            Requirement(ItemNames.Senses),
            Requirement(ItemNames.Operators),
            Requirement(ItemNames.Mazes, 2),
        ]
    ),
    LocationData(
        20005,
        name="Gold Mine",
        description="Farm 1M Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "1M"),
        requirements=[
            Requirement(ItemNames.Senses),
            Requirement(ItemNames.Operators),
            Requirement(ItemNames.Mazes, 3),
        ]
    ),
    LocationData(
        20006,
        name="10M Gold",
        description="Farm 10M Gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "10M"),
        requirements=[
            Requirement(ItemNames.Senses),
            Requirement(ItemNames.Operators),
            Requirement(ItemNames.Mazes, 4),
        ]
    ),
    LocationData(
        20007,
        name="Going for Gold",
        description="Farm 100M gold",
        region=RegionNames.Maze,
        statistic=Statistic(ResourceNames.Gold, "100M"),
        requirements=[
            Requirement(ItemNames.Senses),
            Requirement(ItemNames.Operators),
            Requirement(ItemNames.Mazes, 5),
        ]
    ),
    LocationData(
        20008,
        name="Maze Master",
        description="Farm 2M gold in 1 minute",
        region=RegionNames.Maze,
        timed=TimedStatistic(ResourceNames.Gold, "2M", "1m"),
        requirements=[
            Requirement(ItemNames.Mazes, 5),
            RuleNames.MaxedOutFarm,
        ]
    ),
    # endregion
    # region 21Ks Bones
    LocationData(
        21000,
        name="10 Bones",
        description="Farm 10 Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "10")
    ),
    LocationData(
        21001,
        name="Bone Farmer",
        description="Farm 100 Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "100"),
        requirements=[
            Requirement(ItemNames.Loop),
        ]
    ),
    LocationData(
        21002,
        name="1K Bones",
        description="Farm 1K Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "1K"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Expand, 3),
        ]
    ),
    LocationData(
        21003,
        name="10K Bones",
        description="Farm 10K Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "10K"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Dinosaurs, 2),
            Requirement(ItemNames.Expand, 4),
        ],
    ),
    LocationData(
        21004,
        name="100K Bones",
        description="Farm 100K Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "100K"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Dinosaurs, 3),
            Requirement(ItemNames.Expand, 5),
        ],
    ),
    LocationData(
        21005,
        name="1M Bones",
        description="Farm 1M Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "1M"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Dinosaurs, 4),
            Requirement(ItemNames.Expand, 6),
        ],
    ),
    LocationData(
        21006,
        name="10M Bones",
        description="Farm 1M Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "10M"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Dinosaurs, 4),
            Requirement(ItemNames.Expand, 7),
        ],
    ),
    LocationData(
        21007,
        name="Big Bone Farmer",
        description="Farm 100M Bones",
        region=RegionNames.Dinos,
        statistic=Statistic(ResourceNames.Bone, "100M"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Dinosaurs, 5),
            Requirement(ItemNames.Expand, 8),
        ],
    ),
    LocationData(
        21008,
        name="Dino Master",
        description="Farm 1M bones in 1 minute",
        region=RegionNames.Dinos,
        timed=TimedStatistic(ResourceNames.Bone, "1M", "1m"),
        requirements=[
            Requirement(ItemNames.Loop),
            Requirement(ItemNames.Dinosaurs, 5),
            RuleNames.MaxedOutFarm,
        ]
    ),
    # endregion
    # region 22Ks Weird Substance
    LocationData(
        22000,
        name="A bit weird",
        description="Farm 1 weird substance",
        region=RegionNames.WeirdSubstance,
        statistic=Statistic(ResourceNames.Weird_Substance, "1"),
    ),
    LocationData(
        22001,
        name="10 Weird Substance",
        description="Farm 10 weird substance",
        region=RegionNames.WeirdSubstance,
        statistic=Statistic(ResourceNames.Weird_Substance, "10"),
    ),
    LocationData(
        22002,
        name="That's kinda weird",
        description="Farm 100 weird substance",
        region=RegionNames.WeirdSubstance,
        statistic=Statistic(ResourceNames.Weird_Substance, "100"),
    ),
    LocationData(
        22003,
        name="That's really weird",
        description="Farm 1K weird substance",
        region=RegionNames.WeirdSubstance,
        statistic=Statistic(ResourceNames.Weird_Substance, "1K"),
        requirements=[
            Requirement(ItemNames.Megafarm),
            Requirement(ItemNames.Functions),
            Requirement(ItemNames.Fertilizer, 2),
        ],
    ),
    LocationData(
        22004,
        name="10K Weird Substance",
        description="Farm 10K weird substance",
        region=RegionNames.WeirdSubstance,
        statistic=Statistic(ResourceNames.Weird_Substance, "10K"),
        requirements=[
            Requirement(ItemNames.Megafarm, 2),
            Requirement(ItemNames.Expand, 2),
            Requirement(ItemNames.Fertilizer, 2),
            Requirement(ItemNames.Functions),
        ],
    ),
    LocationData(
        22005,
        name="100K Weird Substance",
        description="Farm 100K weird substance",
        region=RegionNames.WeirdSubstance,
        statistic=Statistic(ResourceNames.Weird_Substance, "100K"),
        requirements=[
            Requirement(ItemNames.Megafarm, 3),
            Requirement(ItemNames.Expand, 3),
            Requirement(ItemNames.Fertilizer, 3),
            Requirement(ItemNames.Functions),
        ],
    ),
    # endregion
    # region 23Ks-24Ks Grass Sanity
    *add_grass_sanity(),
    # endregion
    # region 25Ks Unlock Shop

    *add_all_shops(),

    # endregion
    # region 26Ks Bamboo
    LocationData(
        26000,
        name="10 Bamboo",
        description="Farm 10 Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "10"),
        option=Options.DLC,
    ),
    LocationData(
        26001,
        name="100 Bamboo",
        description="Farm 100 Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "100"),
        option=Options.DLC,
    ),
    LocationData(
        26002,
        name="1K Bamboo",
        description="Farm 1K Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        26003,
        name="10K Bamboo",
        description="Farm 10K Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        26004,
        name="100K Bamboo",
        description="Farm 100K Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "100K"),
        option=Options.DLC,
    ),
    LocationData(
        26005,
        name="1M Bamboo",
        description="Farm 1M Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "1M"),
        option=Options.DLC,
    ),
    LocationData(
        26006,
        name="10M Bamboo",
        description="Farm 10M Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "10M"),
        option=Options.DLC,
    ),
    LocationData(
        26007,
        name="100M Bamboo",
        description="Farm 100M Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "100M"),
        option=Options.DLC,
    ),
    LocationData(
        26008,
        name="1B Bamboo",
        description="Farm 1B Bamboo",
        region=RegionNames.Bamboo,
        statistic=Statistic(ResourceNames.Bamboo, "1B"),
        option=Options.DLC,
    ),
    # endregion
    # region 27Ks Rice
    LocationData(
        27000,
        name="10 Rice",
        description="Farm 10 Rice",
        region=RegionNames.Rice,
        statistic=Statistic(ResourceNames.Rice, "10"),
        option=Options.DLC,
    ),
    LocationData(
        27001,
        name="100 Rice",
        description="Farm 100 Rice",
        region=RegionNames.Rice,
        statistic=Statistic(ResourceNames.Rice, "100"),
        option=Options.DLC,
    ),
    LocationData(
        27002,
        name="1K Rice",
        description="Farm 1K Rice",
        region=RegionNames.Rice,
        statistic=Statistic(ResourceNames.Rice, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        27003,
        name="10K Rice",
        description="Farm 10K Rice",
        region=RegionNames.Rice,
        statistic=Statistic(ResourceNames.Rice, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        27004,
        name="100K Rice",
        description="Farm 100K Rice",
        region=RegionNames.Rice,
        statistic=Statistic(ResourceNames.Rice, "100K"),
        option=Options.DLC,
    ),
    LocationData(
        27005,
        name="1M Rice",
        description="Farm 1M Rice",
        region=RegionNames.Rice,
        statistic=Statistic(ResourceNames.Rice, "1M"),
        option=Options.DLC,
    ),
    # endregion
    # region 28Ks Dynamite
    LocationData(
        28000,
        name="10 Dynamite",
        description="Mine 10 Dynamite",
        region=RegionNames.Dynamite,
        statistic=Statistic(ResourceNames.Dynamite, "10"),
        option=Options.DLC,
    ),
    LocationData(
        28001,
        name="100 Dynamite",
        description="Mine 100 Dynamite",
        region=RegionNames.Dynamite,
        statistic=Statistic(ResourceNames.Dynamite, "100"),
        option=Options.DLC,
    ),
    LocationData(
        28002,
        name="1K Dynamite",
        description="Mine 1K Dynamite",
        region=RegionNames.Dynamite,
        statistic=Statistic(ResourceNames.Dynamite, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        28003,
        name="10K Dynamite",
        description="Mine 10K Dynamite",
        region=RegionNames.Dynamite,
        statistic=Statistic(ResourceNames.Dynamite, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        28004,
        name="100K Dynamite",
        description="Mine 100K Dynamite",
        region=RegionNames.Dynamite,
        statistic=Statistic(ResourceNames.Dynamite, "100K"),
        option=Options.DLC,
    ),
    LocationData(
        28005,
        name="1M Dynamite",
        description="Mine 1M Dynamite",
        region=RegionNames.Dynamite,
        statistic=Statistic(ResourceNames.Dynamite, "1M"),
        option=Options.DLC,
    ),
    # endregion
    # region 29Ks Coal
    LocationData(
        29000,
        name="10 Coal",
        description="Mine 10 Coal",
        region=RegionNames.Coal,
        statistic=Statistic(ResourceNames.Coal, "10"),
        option=Options.DLC,
    ),
    LocationData(
        29001,
        name="100 Coal",
        description="Mine 100 Coal",
        region=RegionNames.Coal,
        statistic=Statistic(ResourceNames.Coal, "100"),
        option=Options.DLC,
    ),
    LocationData(
        29002,
        name="1K Coal",
        description="Mine 1K Coal",
        region=RegionNames.Coal,
        statistic=Statistic(ResourceNames.Coal, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        29003,
        name="10K Coal",
        description="Mine 10K Coal",
        region=RegionNames.Coal,
        statistic=Statistic(ResourceNames.Coal, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        29004,
        name="100K Coal",
        description="Mine 100K Coal",
        region=RegionNames.Coal,
        statistic=Statistic(ResourceNames.Coal, "100K"),
        option=Options.DLC,
    ),
    # endregion
    # region 30Ks Iron
    LocationData(
        30000,
        name="10 Iron",
        description="Mine 10 Iron",
        region=RegionNames.Iron,
        statistic=Statistic(ResourceNames.Iron, "10"),
        option=Options.DLC,
    ),
    LocationData(
        30001,
        name="100 Iron",
        description="Mine 100 Iron",
        region=RegionNames.Iron,
        statistic=Statistic(ResourceNames.Iron, "100"),
        option=Options.DLC,
    ),
    LocationData(
        30002,
        name="1K Iron",
        description="Mine 1K Iron",
        region=RegionNames.Iron,
        statistic=Statistic(ResourceNames.Iron, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        30003,
        name="10K Iron",
        description="Mine 10K Iron",
        region=RegionNames.Iron,
        statistic=Statistic(ResourceNames.Iron, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        30004,
        name="100K Iron",
        description="Mine 100K Iron",
        region=RegionNames.Iron,
        statistic=Statistic(ResourceNames.Iron, "100K"),
        option=Options.DLC,
    ),
    # endregion
    # region 31Ks Quartz
    LocationData(
        31000,
        name="10 Quartz",
        description="Mine 10 Quartz",
        region=RegionNames.Quartz,
        statistic=Statistic(ResourceNames.Quartz, "10"),
        option=Options.DLC,
    ),
    LocationData(
        31001,
        name="100 Quartz",
        description="Mine 100 Quartz",
        region=RegionNames.Quartz,
        statistic=Statistic(ResourceNames.Quartz, "100"),
        option=Options.DLC,
    ),
    LocationData(
        31002,
        name="1K Quartz",
        description="Mine 1K Quartz",
        region=RegionNames.Quartz,
        statistic=Statistic(ResourceNames.Quartz, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        31003,
        name="10K Quartz",
        description="Mine 10K Quartz",
        region=RegionNames.Quartz,
        statistic=Statistic(ResourceNames.Quartz, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        31004,
        name="100K Quartz",
        description="Mine 100K Quartz",
        region=RegionNames.Quartz,
        statistic=Statistic(ResourceNames.Quartz, "100K"),
        option=Options.DLC,
    ),
    # endregion
    # region 32Ks Blocks
    LocationData(
        32000,
        name="10 Blocks",
        description="Mine 10 Blocks",
        region=RegionNames.Block,
        statistic=Statistic(ResourceNames.Block, "10"),
        option=Options.DLC,
    ),
    LocationData(
        32001,
        name="100 Blocks",
        description="Mine 100 Blocks",
        region=RegionNames.Block,
        statistic=Statistic(ResourceNames.Block, "100"),
        option=Options.DLC,
    ),
    LocationData(
        32002,
        name="1K Blocks",
        description="Mine 1K Blocks",
        region=RegionNames.Block,
        statistic=Statistic(ResourceNames.Block, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        32003,
        name="10K Blocks",
        description="Mine 10K Blocks",
        region=RegionNames.Block,
        statistic=Statistic(ResourceNames.Block, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        32004,
        name="100K Blocks",
        description="Mine 100K Blocks",
        region=RegionNames.Block,
        statistic=Statistic(ResourceNames.Block, "100K"),
        option=Options.DLC,
    ),
    # endregion
    # region 33Ks Mushrooms
    LocationData(
        33000,
        name="10 Mushrooms",
        description="Farm 10 Mushrooms",
        region=RegionNames.Mushroom,
        statistic=Statistic(ResourceNames.Mushroom, "10"),
        option=Options.DLC,
    ),
    LocationData(
        33001,
        name="100 Mushrooms",
        description="Farm 100 Mushrooms",
        region=RegionNames.Mushroom,
        statistic=Statistic(ResourceNames.Mushroom, "100"),
        option=Options.DLC,
    ),
    LocationData(
        33002,
        name="1K Mushrooms",
        description="Farm 1K Mushrooms",
        region=RegionNames.Mushroom,
        statistic=Statistic(ResourceNames.Mushroom, "1K"),
        option=Options.DLC,
    ),
    LocationData(
        33003,
        name="10K Mushrooms",
        description="Farm 10K Mushrooms",
        region=RegionNames.Mushroom,
        statistic=Statistic(ResourceNames.Mushroom, "10K"),
        option=Options.DLC,
    ),
    LocationData(
        33004,
        name="100K Mushrooms",
        description="Farm 100K Mushrooms",
        region=RegionNames.Mushroom,
        statistic=Statistic(ResourceNames.Mushroom, "100K"),
        option=Options.DLC,
    ),
    # endregion
    # region 99Ks Timing

    # endregion
]
"""All location data including names, descriptions, regions, and rules."""
