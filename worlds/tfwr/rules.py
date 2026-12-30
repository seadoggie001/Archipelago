from __future__ import annotations

from string import digits
from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, Rule, True_, HasAny, CanReachLocation, CanReachRegion
from .Data.Crops import ALL_CROPS, crop_for_resource
from .Data.Item import ItemNames
from .Data.Location import ALL_LOCATION_DATA
from .Data.Region import ALL_REGION_DATA, RegionNames
from .Data.ResourceNames import ResourceNames
from .Data.RuleNames import RuleNames
from .model.Crop import Crop, CropNames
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

        if regionData.is_dlc and not world.using_dlc():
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
        if valid_options(world.options, location_data.option):
            location = world.get_location(location_data.name)
            world.set_rule(location, resolve_location_rules(world, location_data))


def resolve_location_rules(world: TFWRWorld, loc: LocationData) -> Rule[TFWRWorld]:
    loc_rule = build_base_rule(loc.requirements, loc.rules)
    # If the location has a statistic
    if loc.statistic is not None:
        # Turn the resource into a rule
        loc_rule &= can_obtain_cost_of_producing_crop(world, loc.statistic.key, loc.statistic.num)
    elif loc.region == RegionNames.Crop and loc.single_crop is not None:
        # get the related crop
        crop_name = loc.single_crop
        crop: Crop | None = next((crop for crop in ALL_CROPS if crop.name == crop_name), None)
        if crop is None:
            raise ValueError("Crop is missing from all crops: " + crop_name)
        # get the crop cost
        resource_cost: list[ResourceNames] = world.cost_of_crop(crop.name)
        # for each unique item that the crop costs
        for resource in list(dict.fromkeys(resource_cost)):
            # Find the item that unlocks this resource
            resource_crop = crop_for_resource(resource)
            if resource_crop.item is not None:
                # Require the related item
                loc_rule &= Has(resource_crop.item.value)
    elif loc.region == RegionNames.UnlockShop:
        if loc.unlock is not None and loc.unlock.cost is not None:
            for cost in loc.unlock.cost:
                loc_rule &= can_obtain_resources([cost.name], cost.count)
        loc_rule &= shops_require_previous_shops(loc)
    return loc_rule


def can_obtain_cost_of_producing_crop(world: TFWRWorld, resource: ResourceNames, count: int) -> Rule[TFWRWorld]:
    """Creates a rule that explains what is required to obtain {count} copies of {resource} by checking the related crop and costs"""

    loc_rule: Rule[TFWRWorld] = True_()
    if resource == ResourceNames.Flips:
        # Flips are free
        return loc_rule
    producing_crop = next((crop for crop in ALL_CROPS if crop.result is not None and crop.result == resource), None)
    if producing_crop is None:
        raise ValueError("Unexpected resource without a crop: " + resource.value)
    # Get the cost of the crop
    cost: list[ResourceNames] | None = next((p.cost for p in world.crop_costs if p.name == producing_crop.name), None)
    if cost is not None:
        loc_rule &= can_obtain_resources(cost, count)
    return loc_rule


def can_obtain_resources(cost: list[ResourceNames], count: int) -> Rule[TFWRWorld]:
    loc_rule: Rule[TFWRWorld] = True_()
    if cost is not None and len(cost) > 0:
        # Ensure the cost of this location is also in logic.
        # ie: It's impossible to purchase 1K carrots if you can't get 1K wood

        # For each cost (some items cost multiple items)
        for item_cost in cost:
            # Find a matching location where the crop is the cost and the value matches
            parent_loc = max((p for p in ALL_LOCATION_DATA if
                              p.statistic is not None
                              and p.statistic.key == item_cost
                              and p.statistic.num <= count),
                             default=None,
                             key=lambda p: p.statistic.num)
            # If a location is found, add the reachability of it to the rule
            if parent_loc is not None:
                loc_rule &= CanReachLocation(parent_loc.name)
    # Lazily fix locations missing loop requirements
    if count > 100:
        loc_rule &= Has(ItemNames.Loop.value)
    return loc_rule


def shops_require_previous_shops(loc: LocationData):
    loc_rule: Rule[TFWRWorld] = True_()
    # Get location name without digits
    name = loc.name.rstrip(digits)
    # Get only the digits from the location name
    unlock_num = loc.name.replace(name, "")
    # Require previous shops to be purchased
    for i in range(int(unlock_num)):
        loc_rule &= CanReachLocation(name + str(i))
    return loc_rule


def resolve_region_rules(world: TFWRWorld, region: RegionData) -> Rule[TFWRWorld]:
    rule = build_base_rule(region.requirements, region.rules)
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


def build_base_rule(requirements: list[Requirement] | None, rule_names: list[RuleNames] | None) -> Rule[TFWRWorld]:
    """Converts a list of required items (Requirements) and combinations of items (RuleNames) into RuleBuilder-style rules"""
    rule: Rule[TFWRWorld] = True_()
    if requirements is not None:
        for requirement in requirements:
            rule &= Has(requirement.name.value, count=requirement.count)

    if rule_names is not None:
        for rule_name in rule_names:
            match rule_name:
                case RuleNames.AnyHatItems:
                    rule &= HasAny(ItemNames.Hats.value, ItemNames.TopHat.value)
                case RuleNames.ReallyBigFarm:
                    rule &= Has(ItemNames.Expand.value, 9)
                case RuleNames.CropsThatCanProduceWeirdSubstance:

                    def plant_single_crop(crop_name: CropNames):
                        try:
                            return next((loc.name for loc in ALL_LOCATION_DATA if
                                         loc.single_crop is not None and loc.single_crop == crop_name))
                        except Exception:
                            raise ValueError("Unexpected Location ID not found in data: " + crop_name)

                    rule &= (
                            Has(ItemNames.Grass.value, 2)
                            # Plant Carrots
                            | (CanReachLocation(plant_single_crop(CropNames.Carrot)) & Has(ItemNames.Carrot.value, 2))
                            # Plant Trees
                            | CanReachLocation(plant_single_crop(CropNames.Tree))
                            # Plant Cactus
                            | (CanReachLocation(plant_single_crop(CropNames.Cactus)) & Has(ItemNames.Cactus.value, 2))
                            # Plant Pumpkins
                            | CanReachLocation(plant_single_crop(CropNames.Pumpkin))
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
                    raise ValueError("Great job! You made a rule, but forgot to actually make the rule in rules.py")

    return rule


def set_completion_condition(world: TFWRWorld) -> None:
    """How do you win?"""
    world.set_completion_rule(
        CanReachLocation("Gold Farmer", options=[OptionFilter(Goal, Goal.option_gold)])
        | CanReachLocation("Size Matters", options=[OptionFilter(Goal, Goal.option_dinosaur_tail)])
    )
