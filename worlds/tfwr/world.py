from collections.abc import Mapping
from typing import Any

import copy

# Imports of base Archipelago modules must be absolute.
from worlds.AutoWorld import World

from . import items, locations, options, regions, rules, web_world
from .Data.Crops import ALL_CROPS
from .Data.Region import RegionNames
from .Data.ResourceNames import ResourceNames
from .model.Crop import Crop, CropNames


class TFWRWorld(World):
    """
    Program and optimize a drone to automate a farm and watch it do the work for you. Collect resources to unlock better technology and become the most efficient farmer in the world. Improve your problem solving and coding skills.
    """

    game = "The Farmer Was Replaced"

    web = web_world.TFWRWebWorld()

    options_dataclass = options.TFWROptions
    options: options.TFWROptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = RegionNames.Start

    def __init__(self, multiworld: Any, player: int):
        super().__init__(multiworld, player)
        self.crop_costs: list[Crop] = self.randomize_crop_cost()
        self.filler_item_pool: dict[str, int | None] = {}

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.TFWRItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        # Load selected options into the slot data
        slot_data = self.options.as_dict(
            "goal",
            "crop_cost",
            "grass_sanity",
            "crop_target_10",
            "crop_target_100",
            "crop_target_1K",
            "crop_target_10K",
            "crop_target_100K",
            "crop_target_1M",
            "crop_target_10M",
            "crop_target_100M",
            "crop_target_1B",
        )
        if options.CropCost:
            for crop in self.crop_costs:
                slot_data["crops." + crop.name] = crop.cost

        return slot_data

    def pre_fill(self):
        from BaseClasses import CollectionState
        from Fill import sweep_from_pool
        state = sweep_from_pool(CollectionState(self.multiworld), self.multiworld.itempool)
        unreachable_locations = [location for location in self.get_locations() if not location.can_reach(state)]
        assert not unreachable_locations, f"All state can't reach all locations: {unreachable_locations}"

    def randomize_crop_cost(self):

        # The result of any starting crop can be used in a cost
        allowed_costs: list[ResourceNames] = []
        for p in copy.deepcopy(ALL_CROPS):
            if p.starting_crop and p.result is not None:
                allowed_costs.append(p.result)

        shuffled_crops: list[Crop] = []
        # Shuffle the order of crops by tier
        for tier in range(0, 5):
            temp_crops: list[Crop] = [crop for crop in copy.deepcopy(ALL_CROPS) if crop.tier == tier]
            self.random.shuffle(temp_crops)
            shuffled_crops.extend(temp_crops)

        # For each crop
        for crop in shuffled_crops:
            # Don't add costs to crops without a randomized cost
            if not crop.randomized_cost:
                pass
            else:
                # Everything else will cost at least 1 item
                min_cost = 1
                # Random chance for costing 2 items (configurable?)
                if self.random.randint(1, 10) > 7:
                    min_cost = 2

                # Don't get more ingredients than are available
                k = min(min_cost, len(allowed_costs))

                # Randomly select the ingredients
                chosen_costs: list[ResourceNames] = self.random.sample(list(allowed_costs), k=k)

                # Add the crop with the randomized cost to the list
                crop.cost = chosen_costs

            if crop.used_for_cost and crop.result:
                # This item can be used as an ingredient now
                allowed_costs.append(crop.result)
        return shuffled_crops

    def cost_of_crop(self, name: CropNames) -> list[ResourceNames]:
        try:
            return next((p.cost for p in self.crop_costs if p.name == name))
        except Exception:
            raise ValueError("cost_of_crop: Failed to locate crop with name of " + name)

    def using_dlc(self) -> bool:
        return self.options.dlc.value == 1
