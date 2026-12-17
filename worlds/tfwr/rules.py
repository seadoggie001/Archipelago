from __future__ import annotations

from string import digits
from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, Rule, True_, HasAny, CanReachLocation, CanReachRegion
from .Data.Crops import ALL_CROPS
from .Data.Item import ItemNames
from .Data.Location import ALL_LOCATION_DATA
from .Data.Region import ALL_REGION_DATA, RegionNames
from .Data.ResourceNames import ResourceNames
from .Data.RuleNames import RuleNames
from .model.Crop import CropNames, Crop
from .model.LocationData import LocationData
from .model.RegionData import RegionData
from .model.Requirement import Requirement
from .options import valid_options, Goal

if TYPE_CHECKING:
    from .world import TFWRWorld


# Rules define the requirements to move between regions (as in, use an entrance)


def set_all_rules(world: TFWRWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: TFWRWorld) -> None:
    regionData: RegionData
    for regionData in ALL_REGION_DATA:
        entrance_names = []

        if regionData.is_dlc and world.options.dlc.value == 0:
            continue
        region = world.get_region(regionData.name)
        # if we're using crop randomization and this is a crop-region
        if world.options.crop_cost.value and regionData.resource:
            # Locate the produced crop
            crop = next(c for c in world.crop_costs if c.result == regionData.resource)
            # For each unique crop required to plant this crop
            for crop_cost in list(dict.fromkeys(crop.cost)):
                # Find the region associated with that crop
                region_name_to_connect = next(c for c in ALL_REGION_DATA if c.resource == crop_cost).name
                if region_name_to_connect == RegionNames.Hay:
                    region_name_to_connect = RegionNames.Crop
                # Define an entrance name
                name = f"{region_name_to_connect} -> {regionData.name}"
                # Connect the two regions
                world.get_region(region_name_to_connect).connect(region, name)
                # Save the entrance name
                entrance_names.append(name)

        # If no entrance names were created
        if entrance_names.__len__() == 0:
            # Set up entrance if needed
            if regionData.parent is not None:
                world.get_region(regionData.parent).connect(region, regionData.entrance_name)
                entrance_names = [regionData.entrance_name]

        for entrance_name in entrance_names:
            entrance = world.get_entrance(entrance_name)
            world.set_rule(entrance, resolve_region_rules(world, regionData))


def set_all_location_rules(world: TFWRWorld) -> None:
    for location_data in ALL_LOCATION_DATA:
        if location_data.requirements is not None and valid_options(world.options, location_data.option):
            location = world.get_location(location_data.name)
            world.set_rule(location, resolve_location_rules(world, location_data))


def resolve_location_rules(world: TFWRWorld, loc: LocationData) -> Rule[TFWRWorld]:
    loc_rule = parse_requirements(loc.requirements)
    # If the location has a statistic
    if loc.statistic is not None:
        cost: list[str] | None
        # Get the cost of the crop
        cost = next((p.cost for p in world.crop_costs if p.name.lower() == loc.statistic.key), None)
        # If the crop has a cost
        if cost is not None and len(cost) > 1:
            # Ensure the cost of this location is also in logic.
            # ie: It's impossible to purchase 1K carrots if you can't get 1K wood

            # For each cost (some items cost multiple items)
            for item_cost in cost:
                # Find a matching location where the crop is the cost and the value matches
                parent_loc = next((p for p in ALL_LOCATION_DATA if
                                   p.statistic is not None
                                   and p.statistic.key == item_cost
                                   and p.statistic.value == loc.statistic.value),
                                  None)
                # If a location is found, add the reachability of it to the rule
                if parent_loc is not None:
                    loc_rule &= CanReachLocation(parent_loc.name)
            # print(loc.name + "\t--\t" + loc_rule.resolve(world).explain_str())
        # Lazily fix locations missing loop requirements
        if parse_statistic(loc.statistic.value) > 100:
            loc_rule &= Has(ItemNames.Loop.value)
    elif loc.region == RegionNames.Crop.value and loc.achievement is not None:
        # get the related crop
        crop = loc.achievement.replace("PLANT_", "").replace("CARROTS", "CARROT").lower()
        # get the crop cost
        try:
            resource_cost: list[ResourceNames] = next((p.cost for p in world.crop_costs if p.name.lower() == crop))
        except Exception as e:
            print("Failed to locate crop with name of " + crop + " in the crop_costs")
            raise
        # for each unique item that the crop costs
        for resource in list(dict.fromkeys(resource_cost)):
            # Find the item that unlocks this resource
            item_name = next((crop.item for crop in world.crop_costs if crop.result == resource))
            if item_name is not None:
                # Require the related item
                loc_rule &= Has(item_name)
    elif loc.region == RegionNames.UnlockShop.value:
        if loc.unlock is not None and loc.unlock.cost is not None:
            for cost in loc.unlock.cost:
                crop_for_resource:Crop|None = next((crop for crop in ALL_CROPS if crop.result is not None and crop.result == cost.name), None)
                if crop_for_resource is None:
                    raise ValueError("Unexpected resource without a crop: " + cost.name.value)
                loc_rule &= rule_from_cost(world, loc_rule, crop_for_resource.name, cost.count)
        # Get location name without digits
        name = loc.name.rstrip(digits)
        # Get only the digits from the location name
        unlock_num = loc.name.replace(name, "")
        # Require previous shops to be purchased
        for i in range(int(unlock_num)):
            loc_rule &= CanReachLocation(name + str(i))
    return loc_rule


def rule_from_cost(world: TFWRWorld, loc_rule:Rule[TFWRWorld], crop:CropNames, count:int) -> Rule[TFWRWorld]:
    cost: list[str] | None
    # Get the cost of the crop
    cost = next((p.cost for p in world.crop_costs if p.name.lower() == crop.value), None)
    # If the crop has a cost
    if cost is not None and len(cost) > 1:
        # Ensure the cost of this location is also in logic.
        # ie: It's impossible to purchase 1K carrots if you can't get 1K wood

        # For each cost (some items cost multiple items)
        for item_cost in cost:
            # Find a matching location where the crop is the cost and the value matches
            parent_loc = next((p for p in ALL_LOCATION_DATA if
                               p.statistic is not None
                               and crop.value == item_cost
                               and parse_statistic(p.statistic.value) == count),
                              None)
            # If a location is found, add the reachability of it to the rule
            if parent_loc is not None:
                loc_rule &= CanReachLocation(parent_loc.name)
        # print(loc.name + "\t--\t" + loc_rule.resolve(world).explain_str())
    # Lazily fix locations missing loop requirements
    if count > 100:
        loc_rule &= Has(ItemNames.Loop.value)
    return loc_rule


def parse_statistic(num: str) -> int:
    if num[-1].isalpha():
        multiplier = num[-1]
        value = int(num[:-1])
        if multiplier == "K":
            return value * 1000
        elif multiplier == "M":
            return value * 1000 * 1000
        elif multiplier == "B":
            return value * 1000 * 1000 * 1000
        else:
            raise ValueError("I don't know what this value is. " + num)
    else:
        return int(num)


def resolve_region_rules(world: TFWRWorld, region: RegionData) -> Rule[TFWRWorld]:
    rule = parse_requirements(region.requirements)
    # If this region is for a crop (ie: it produces a resource)
    if region.resource is not None:
        # Find the related crop cost
        try:
            crop = next(v for v in ALL_CROPS if v.result is not None and v.result == region.resource)
        except Exception as e:
            print("Failed to find crop for region: " + region.name + " resource: " + region.resource)
            raise e

        def region_for_cost(cost: str) -> str:
            return next(v for v in ALL_REGION_DATA if v.resource == cost).name

        for cost_item in crop.cost:
            rule &= CanReachRegion(region_for_cost(cost_item))
    return rule


def parse_requirements(requirements: list[Requirement | str | ItemNames] | None) -> Rule[TFWRWorld]:
    """Converts a list of requirements into OptionBuilder-style rules"""
    rule: Rule[TFWRWorld] = True_()
    if requirements is None:
        return rule

    for requirement in requirements:
        if isinstance(requirement, RuleNames):
            match requirement:
                case RuleNames.AnyHatItems:
                    rule &= HasAny(ItemNames.Hats.value, ItemNames.TopHat.value)
                case RuleNames.ReallyBigFarm:
                    rule &= Has(ItemNames.Expand.value, 9)
                case RuleNames.CropsThatCanProduceWeirdSubstance:

                    def find_location_by_id(number):
                        for loc in ALL_LOCATION_DATA:
                            if loc.id == number:
                                return loc.name
                        raise ValueError("Unexpected Location ID not found in data: " + number)

                    rule &= (
                            Has(ItemNames.Grass.value, 2)
                            # Plant Carrots
                            | (CanReachLocation(find_location_by_id(12002)) & Has(ItemNames.Carrot.value, 2))
                            # Plant Trees
                            | CanReachLocation(find_location_by_id(12006))
                            # Plant Carrots
                            | (CanReachLocation(find_location_by_id(12005)) & Has(ItemNames.Cactus.value, 2))
                            # Plant Pumpkins
                            | CanReachLocation(find_location_by_id(12003))
                    )
                case RuleNames.MaxedOutFarm:
                    rule &= Has(ItemNames.Expand.value, 9)
                    rule &= Has(ItemNames.Drone_Speed.value, 5)
                    rule &= Has(ItemNames.Megafarm.value, 5)
                    rule &= Has(ItemNames.Functions.value)
                case RuleNames.CanTill:
                    rule &= Has(ItemNames.Carrot.value)
                case _:
                    # throw some error
                    raise ValueError(
                        "Great job! You made a rule, but forgot to actually make the rule in rules.py")
        # If it's an ItemName
        elif isinstance(requirement, ItemNames):
            rule &= Has(requirement.value)
        # If it's a requirement object
        elif isinstance(requirement, Requirement):
            rule &= Has(requirement.name, count=requirement.count)
        else:
            raise ValueError("I have no idea what this rule is. Found: {0}".format(requirement))
    return rule


def set_completion_condition(world: TFWRWorld) -> None:
    """How do you win?"""
    world.set_completion_rule(
        CanReachLocation("Gold Farmer", options=[OptionFilter(Goal, Goal.option_gold)])
        | CanReachLocation("Size Matters", options=[OptionFilter(Goal, Goal.option_dinosaur_tail)])
    )
